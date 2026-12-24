// LeetCode #1393 bench -- Go: the star arm: open trips in a map by
// id, completed route totals in a map by (from, to) pair. O(1) per op.
package main

import "fmt"

type pair struct{ a, b int64 }

type undergroundSystem struct {
	open   map[int64]pair
	routes map[pair]pair
}

func newUndergroundSystem() *undergroundSystem {
	return &undergroundSystem{open: make(map[int64]pair), routes: make(map[pair]pair)}
}

func (s *undergroundSystem) checkIn(id, station, t int64) {
	s.open[id] = pair{station, t}
}

func (s *undergroundSystem) checkOut(id, station, t int64) {
	trip := s.open[id]
	delete(s.open, id)
	route := s.routes[pair{trip.a, station}]
	s.routes[pair{trip.a, station}] = pair{route.a + t - trip.b, route.b + 1}
}

func (s *undergroundSystem) getAverageTime(from, to int64) float64 {
	route := s.routes[pair{from, to}]
	return float64(route.a) / float64(route.b)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(1393)
	check := int64(0)
	for w := 0; w < 20; w++ {
		sys := newUndergroundSystem()
		t := int64(0)
		for i := 0; i < 100000; i++ {
			id := int64(i % 10000)
			from := nextRandom(&seed)%100 + 1
			to := nextRandom(&seed)%100 + 1
			t += nextRandom(&seed)%5 + 1
			sys.checkIn(id, from, t)
			t += nextRandom(&seed)%20 + 1
			sys.checkOut(id, to, t)
			if i%100 == 99 {
				check = (check*131 + int64(sys.getAverageTime(from, to)*1000.0+0.5)) % 1000000007
			}
		}
	}
	fmt.Printf("1393 bench checksum %d\n", check)
}
