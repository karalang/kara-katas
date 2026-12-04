// LeetCode #1386 bench -- Go: the ★ arm: the taken seats of each row that
// has any kept as a bit mask in a map; such a row holds two groups when
// seats 2 to 9 are free, else one when the left, middle or right block
// is; every other row holds two.
package main

import "fmt"

func maxNumberOfFamilies(n int32, reservedSeats [][2]int32) int32 {
	taken := make(map[int32]int32)
	for _, seat := range reservedSeats {
		taken[seat[0]] |= 1 << seat[1]
	}
	const left, middle, right = 0b0000111100, 0b0011110000, 0b1111000000
	groups := 2 * (n - int32(len(taken)))
	for _, mask := range taken {
		if mask&(left|right) == 0 {
			groups += 2
		} else if mask&left == 0 || mask&middle == 0 || mask&right == 0 {
			groups += 1
		}
	}
	return groups
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const rows = 4000
	seed := int64(1386)
	taken := make([]bool, 10*rows)
	reserved := make([][2]int32, 0, 10000)
	for len(reserved) < 10000 {
		at := nextRandom(&seed) % (10 * rows)
		if !taken[at] {
			taken[at] = true
			reserved = append(reserved, [2]int32{int32(at/10 + 1), int32(at%10 + 1)})
		}
	}
	check := int64(0)
	for round := 0; round < 1000; round++ {
		seed = (seed + check) % 2147483648
		i := nextRandom(&seed) % 10000
		at := nextRandom(&seed) % (10 * rows)
		if !taken[at] {
			taken[(reserved[i][0]-1)*10+reserved[i][1]-1] = false
			taken[at] = true
			reserved[i] = [2]int32{int32(at/10 + 1), int32(at%10 + 1)}
		}
		check = (check*131 + int64(maxNumberOfFamilies(1000000000, reserved))) % 1000000007
	}
	fmt.Printf("1000 rounds over 10^4 seats in 10^9 rows: checksum %d\n", check)
}
