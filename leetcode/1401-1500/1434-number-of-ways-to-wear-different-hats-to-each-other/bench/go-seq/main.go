package main

import "fmt"

func numberWays(hats [][]int32) int32 {
	const modulus = 1000000007
	n := len(hats)
	likers := make([][]int, 41)
	for p, liked := range hats {
		for _, h := range liked {
			likers[h] = append(likers[h], p)
		}
	}
	ways := make([]int64, 1<<n)
	ways[0] = 1
	for h := 1; h <= 40; h++ {
		for mask := (1 << n) - 1; mask >= 0; mask-- {
			if ways[mask] == 0 {
				continue
			}
			for _, p := range likers[h] {
				if mask&(1<<p) == 0 {
					next := mask | (1 << p)
					ways[next] = (ways[next] + ways[mask]) % modulus
				}
			}
		}
	}
	return int32(ways[(1<<n)-1])
}

func main() {
	var seed int64 = 1434
	var check int64 = 0
	for c := 0; c < 1000; c++ {
		hats := make([][]int32, 0, 10)
		for p := 0; p < 10; p++ {
			seed = (seed*1103515245 + 12345) % 2147483648
			want := int(10 + seed/65536%31)
			liked := make([]int32, 0, want)
			taken := make([]bool, 41)
			for len(liked) < want {
				seed = (seed*1103515245 + 12345) % 2147483648
				h := 1 + seed/65536%40
				if !taken[h] {
					taken[h] = true
					liked = append(liked, int32(h))
				}
			}
			hats = append(hats, liked)
		}
		check = (check*131 + int64(numberWays(hats))) % 1000000007
	}
	fmt.Printf("1000 cases of 10 people: checksum %d\n", check)
}
