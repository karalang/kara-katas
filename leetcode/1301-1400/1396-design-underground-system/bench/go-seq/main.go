// LeetCode #1396 bench -- Go: each passenger's check-in kept in a map by
// id, each route's total and count in a map keyed by the pair of station
// names.
package main

import "fmt"

type checkIn struct {
	station string
	t       int32
}

type route struct {
	start, end string
}

type tally struct {
	total, count int64
}

type UndergroundSystem struct {
	inside map[int32]checkIn
	routes map[route]tally
}

func NewUndergroundSystem() *UndergroundSystem {
	return &UndergroundSystem{inside: map[int32]checkIn{}, routes: map[route]tally{}}
}

func (u *UndergroundSystem) CheckIn(id int32, stationName string, t int32) {
	u.inside[id] = checkIn{stationName, t}
}

func (u *UndergroundSystem) CheckOut(id int32, stationName string, t int32) {
	c := u.inside[id]
	delete(u.inside, id)
	r := route{c.station, stationName}
	old := u.routes[r]
	u.routes[r] = tally{old.total + int64(t-c.t), old.count + 1}
}

func (u *UndergroundSystem) GetAverageTime(startStation, endStation string) float64 {
	v := u.routes[route{startStation, endStation}]
	return float64(v.total) / float64(v.count)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	stations := []string{"Leyton", "Paradise", "Cambridge", "Waterloo", "Bank", "Angel", "Oval", "Temple"}
	seed := int64(1396)
	system := NewUndergroundSystem()
	inside := make([]int64, 1000)
	for i := range inside {
		inside[i] = -1
	}
	seen := make([]bool, 64)
	routes := []int64{}
	t := int64(0)
	asked := 0
	check := int64(0)
	for i := 0; i < 3000000; i++ {
		t += 1 + nextRandom(&seed)%20
		if nextRandom(&seed)%3 == 2 && len(routes) > 0 {
			r := routes[nextRandom(&seed)%int64(len(routes))]
			average := system.GetAverageTime(stations[r/8], stations[r%8])
			check = (check*131 + int64(average*100000.0)) % 1000000007
			asked++
			continue
		}
		rider := nextRandom(&seed) % 1000
		s := nextRandom(&seed) % 8
		if inside[rider] >= 0 {
			system.CheckOut(int32(rider), stations[s], int32(t))
			r := inside[rider]*8 + s
			if !seen[r] {
				seen[r] = true
				routes = append(routes, r)
			}
			inside[rider] = -1
		} else {
			system.CheckIn(int32(rider), stations[s], int32(t))
			inside[rider] = s
		}
	}
	fmt.Printf("3 * 10^6 operations: %d averages, checksum %d\n", asked, check)
}
