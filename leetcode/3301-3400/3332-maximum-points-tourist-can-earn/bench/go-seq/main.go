// LeetCode #3332 -- the bench in Go, the ★ arm: a table by city of the
// most points with the tourist there at the start of a day, rolled
// forward one day at a time: from each city, staying earns that day's
// stay score, and moving earns the travel score to where it goes.
package main

import "fmt"

func maxScore(n, k int, stayScore, travelScore [][]int64) int64 {
	best := make([]int64, n)
	for day := 0; day < k; day++ {
		next := make([]int64, n)
		for from := 0; from < n; from++ {
			for to := 0; to < n; to++ {
				var earned int64
				if to == from {
					earned = stayScore[day][from]
				} else {
					earned = travelScore[from][to]
				}
				next[to] = max(next[to], best[from]+earned)
			}
		}
		best = next
	}
	var answer int64
	for _, v := range best {
		answer = max(answer, v)
	}
	return answer
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func randomScores(seed *int64, n, k int, top int64) ([][]int64, [][]int64) {
	stay := make([][]int64, k)
	for d := range stay {
		stay[d] = make([]int64, n)
		for i := range stay[d] {
			stay[d][i] = 1 + nextRandom(seed)%top
		}
	}
	travel := make([][]int64, n)
	for i := range travel {
		travel[i] = make([]int64, n)
		for j := range travel[i] {
			if i != j {
				travel[i][j] = 1 + nextRandom(seed)%top
			}
		}
	}
	return stay, travel
}

func main() {
	// 10 tours of 200 cities and 200 days, the constraints' most, scores
	// from 1 to a top of 1 to 100, all drawn before any is answered
	seed := int64(3332)
	stays := [][][]int64{}
	travels := [][][]int64{}
	for c := 0; c < 10; c++ {
		top := 1 + nextRandom(&seed)%100
		s, t := randomScores(&seed, 200, 200, top)
		stays = append(stays, s)
		travels = append(travels, t)
	}
	var total, check int64
	for c := range stays {
		score := maxScore(200, 200, stays[c], travels[c])
		total += score
		check = (check*31 + score) % 1000000007
	}
	fmt.Printf("%d tours of 200 cities and 200 days: sum %d, checksum %d\n", len(stays), total, check)
}
