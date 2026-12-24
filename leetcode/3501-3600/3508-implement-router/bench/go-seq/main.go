// LeetCode #3508 bench -- Go: the star arm
// (FIFO queue + triple set + per-destination
// timestamp slice with head index and binary
// search) on one router of limit 10000 driven
// through 1000000 calls generated from the LCG
// (seed 3508), four draws per call: the kind is
// add 6/10, forward 2/10, get_count 2/10; the
// timestamp clock starts at 1 and advances by
// 0..2 on every call, so add timestamps are
// non-decreasing; an add names a source in
// 1..1000 and a destination in 1..64, and a
// get_count names a destination in 1..64 and the
// window ending at the clock, starting 0..4999
// ticks earlier (clamped to 1). Every result
// folds into the checksum by (check * 131 +
// got % 1000000007) % 1000000007, tagged by
// kind: an add folds 11 for true and 10 for
// false; a forward folds 20 when empty,
// otherwise 21 then source, destination and
// timestamp; a get_count folds 30 then the
// count. Generation is inside the timed region
// for every implementation. The queue is a slice
// with a head index, compacted like the
// per-destination timestamp slices.

package main

import (
	"fmt"
	"sort"
)

type packet [3]int64

type destTimes struct {
	times []int64
	head  int
}

type router struct {
	limit   int64
	queue   []packet
	qhead   int
	present map[packet]bool
	byDest  map[int64]*destTimes
}

func newRouter(memoryLimit int64) *router {
	return &router{
		limit:   memoryLimit,
		present: make(map[packet]bool),
		byDest:  make(map[int64]*destTimes),
	}
}

func (r *router) dropOldest() packet {
	p := r.queue[r.qhead]
	r.qhead++
	if r.qhead >= 1024 && r.qhead*2 >= len(r.queue) {
		r.queue = append([]packet{}, r.queue[r.qhead:]...)
		r.qhead = 0
	}
	delete(r.present, p)
	entry := r.byDest[p[1]]
	entry.head++
	if entry.head >= 1024 &&
		entry.head*2 >= len(entry.times) {
		entry.times = append([]int64{},
			entry.times[entry.head:]...)
		entry.head = 0
	}
	return p
}

func (r *router) addPacket(source, destination,
	timestamp int64) bool {
	if r.limit <= 0 {
		return false
	}
	p := packet{source, destination, timestamp}
	if r.present[p] {
		return false
	}
	if int64(len(r.queue)-r.qhead) >= r.limit {
		r.dropOldest()
	}
	r.queue = append(r.queue, p)
	r.present[p] = true
	entry := r.byDest[destination]
	if entry == nil {
		entry = &destTimes{}
		r.byDest[destination] = entry
	}
	entry.times = append(entry.times, timestamp)
	return true
}

func (r *router) forwardPacket() []int64 {
	if len(r.queue)-r.qhead == 0 {
		return nil
	}
	p := r.dropOldest()
	return []int64{p[0], p[1], p[2]}
}

func (r *router) getCount(destination, startTime,
	endTime int64) int64 {
	entry := r.byDest[destination]
	if entry == nil {
		return 0
	}
	lo := sort.Search(len(entry.times),
		func(i int) bool {
			return entry.times[i] >= startTime
		})
	if lo < entry.head {
		lo = entry.head
	}
	hi := sort.Search(len(entry.times),
		func(i int) bool {
			return entry.times[i] > endTime
		})
	if hi <= lo {
		return 0
	}
	return int64(hi - lo)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func foldCheck(check, got int64) int64 {
	return (check*131 + got%1000000007) % 1000000007
}

func main() {
	var seed int64 = 3508
	var check int64
	var clock int64 = 1
	r := newRouter(10000)
	for i := 0; i < 1000000; i++ {
		rk := nextRandom(&seed)
		ra := nextRandom(&seed)
		rb := nextRandom(&seed)
		rc := nextRandom(&seed)
		clock += rc % 3
		switch {
		case rk%10 < 6:
			ok := r.addPacket(1+ra%1000, 1+rb%64, clock)
			if ok {
				check = foldCheck(check, 11)
			} else {
				check = foldCheck(check, 10)
			}
		case rk%10 < 8:
			p := r.forwardPacket()
			if len(p) == 0 {
				check = foldCheck(check, 20)
			} else {
				check = foldCheck(check, 21)
				check = foldCheck(check, p[0])
				check = foldCheck(check, p[1])
				check = foldCheck(check, p[2])
			}
		default:
			start := clock - ra%5000
			if start < 1 {
				start = 1
			}
			check = foldCheck(check, 30)
			check = foldCheck(check,
				r.getCount(1+rb%64, start, clock))
		}
	}
	fmt.Printf("1000000 ops: checksum %d\n", check)
}
