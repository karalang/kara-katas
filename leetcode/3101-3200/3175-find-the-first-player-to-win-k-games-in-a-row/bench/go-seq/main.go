// Mirror of winner.kara's bench (the ★ arm).
package main

import "fmt"

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func findWinningPlayer(skills []int64, k int64) int64 {
	front := 0
	wins := int64(0)
	for i := 1; i < len(skills); i++ {
		if skills[i] > skills[front] {
			front = i
			wins = 1
		} else {
			wins++
		}
		if wins == k {
			return int64(front)
		}
	}
	return int64(front)
}

func main() {
	seed := int64(3175)
	arrays := make([][]int64, 0, 20)
	for a := 0; a < 20; a++ {
		skills := make([]int64, 100000)
		for i := range skills {
			skills[i] = int64(i + 1)
		}
		for i := int64(99999); i >= 1; i-- {
			r := nextRandom(&seed) * 32768
			r += nextRandom(&seed)
			j := r % (i + 1)
			skills[i], skills[j] = skills[j], skills[i]
		}
		arrays = append(arrays, skills)
	}
	total := int64(0)
	check := int64(0)
	for _, skills := range arrays {
		for p := 0; p < 30; p++ {
			winner := findWinningPlayer(skills, int64(1)<<p)
			total += winner
			check = (check*31 + winner + 1) % 1000000007
		}
	}
	fmt.Printf("20 arrays of 100000 skills, 30 values of k: index sum %d, checksum %d\n", total, check)
}
