// LeetCode #2671: Frequency Tracker -- the ★ arm in Go, benched: a map of
// each number's count and a slice of how many numbers have each count;
// the same workload as tracker.kara.
package main

import "fmt"

type FrequencyTracker struct {
	count  map[int64]int64
	having []int64
}

func newFrequencyTracker() *FrequencyTracker {
	return &FrequencyTracker{count: map[int64]int64{}, having: []int64{0}}
}

func (t *FrequencyTracker) add(number int64) {
	c := t.count[number]
	if c > 0 {
		t.having[c]--
	}
	if c+1 == int64(len(t.having)) {
		t.having = append(t.having, 0)
	}
	t.having[c+1]++
	t.count[number] = c + 1
}

func (t *FrequencyTracker) deleteOne(number int64) {
	c := t.count[number]
	if c == 0 {
		return
	}
	t.having[c]--
	if c > 1 {
		t.having[c-1]++
	}
	t.count[number] = c - 1
}

func (t *FrequencyTracker) hasFrequency(frequency int64) bool {
	return frequency < int64(len(t.having)) && t.having[frequency] > 0
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(2671)
	pool := make([]int64, 50000)
	for i := range pool {
		a := nextRandom(&seed)
		b := nextRandom(&seed)
		pool[i] = (a*32768+b)%100000 + 1
	}
	t := newFrequencyTracker()
	check := int64(0)
	for step := int64(0); step < 10000000; step++ {
		kind := nextRandom(&seed) % 4
		if kind == 3 {
			f := nextRandom(&seed)%40 + 1
			answer := int64(1)
			if t.hasFrequency(f) {
				answer = 2
			}
			check = (check*1009 + answer + step%7) % 1000000007
		} else {
			a := nextRandom(&seed)
			b := nextRandom(&seed)
			number := pool[(a*32768+b)%50000]
			if kind == 2 {
				t.deleteOne(number)
			} else {
				t.add(number)
			}
		}
	}
	fmt.Printf("10000000 operations on 50000 numbers: checksum %d\n", check)
}
