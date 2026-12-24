// LeetCode #1989 bench -- Go: the star arm (two-pointer greedy
// over the catcher and target index queues) on 100 rounds of 50000-element random teams from the LCG (each person 0 or 1, dist 1 to 4 drawn first each round).
package main

import "fmt"

func maxPeopleCaughtTag(team []int64, dist int64) int64 {
	var catchers []int64
	var targets []int64
	for i := 0; i < len(team); i++ {
		if team[i] == 1 {
			catchers = append(catchers, int64(i))
		} else {
			targets = append(targets, int64(i))
		}
	}
	i, j := 0, 0
	var caught int64
	for i < len(catchers) && j < len(targets) {
		if targets[j] < catchers[i]-dist {
			j++
		} else if targets[j] <= catchers[i]+dist {
			caught++
			i++
			j++
		} else {
			i++
		}
	}
	return caught
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func benchCase(seed *int64, n int64) ([]int64, int64) {
	dist := 1 + nextRandom(seed)%4
	team := make([]int64, n)
	for i := int64(0); i < n; i++ {
		team[i] = nextRandom(seed) % 2
	}
	return team, dist
}

func main() {
	var seed int64 = 1989
	var check int64
	for round := 0; round < 100; round++ {
		team, dist := benchCase(&seed, 50000)
		got := maxPeopleCaughtTag(team, dist)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("100 rounds of 50000 random teams: checksum %d\n", check)
}
