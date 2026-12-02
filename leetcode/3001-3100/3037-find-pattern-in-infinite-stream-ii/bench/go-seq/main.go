// LeetCode #3037: Find Pattern in Infinite Stream II -- the bench twin of
// stream.kara: KMP on the bits as they come, the failure table built
// first and each bit read once.
package main

import "fmt"

type InfiniteStream struct {
	bits []int64
	at   int64
}

func (s *InfiniteStream) Next() int64 {
	bit := s.bits[s.at%int64(len(s.bits))]
	s.at++
	return bit
}

func findPattern(stream *InfiniteStream, pattern []int64) int64 {
	m := len(pattern)
	fail := make([]int, m)
	k := 0
	for i := 1; i < m; i++ {
		for k > 0 && pattern[i] != pattern[k] {
			k = fail[k-1]
		}
		if pattern[i] == pattern[k] {
			k++
		}
		fail[i] = k
	}
	matched := 0
	var read int64
	for {
		bit := stream.Next()
		read++
		for matched > 0 && bit != pattern[matched] {
			matched = fail[matched-1]
		}
		if bit == pattern[matched] {
			matched++
		}
		if matched == m {
			return read - int64(m)
		}
	}
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const count, rounds = 200, int64(15)
	seed := int64(3037)
	streams := make([]InfiniteStream, count)
	patterns := make([][]int64, count)
	for c := 0; c < count; c++ {
		n := 20000 + nextRandom(&seed)%20000
		bits := make([]int64, n)
		for i := range bits {
			if nextRandom(&seed)%8 < 7 {
				bits[i] = 1
			}
		}
		length := 1000 + nextRandom(&seed)%9001
		from := nextRandom(&seed) % n
		patterns[c] = make([]int64, length)
		for i := int64(0); i < length; i++ {
			patterns[c][i] = bits[(from+i)%n]
		}
		streams[c] = InfiniteStream{bits, 0}
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for c := 0; c < count; c++ {
			streams[c].at = 0
			check = (check*31 + findPattern(&streams[c], patterns[c]) + round) % 1000000007
		}
	}
	fmt.Printf("%d streams of 20000 to 39999 bits, %d rounds: checksum %d\n", count, rounds, check)
}
