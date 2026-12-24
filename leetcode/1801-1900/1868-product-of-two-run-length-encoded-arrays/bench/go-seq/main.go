// LeetCode #1868 bench -- Go: the star arm (two pointers over both
// encodings) on 100 rounds of 20000 pairs of frequency 5 against
// 25000 pairs of frequency 4, values 1 to 100 from the LCG.
package main

import "fmt"

func rleProduct(enc1, enc2 [][2]int64) [][2]int64 {
	var out [][2]int64
	i, j := 0, 0
	rem1, rem2 := enc1[0][1], enc2[0][1]
	for i < len(enc1) && j < len(enc2) {
		take := rem1
		if rem2 < take {
			take = rem2
		}
		prod := enc1[i][0] * enc2[j][0]
		if len(out) > 0 && out[len(out)-1][0] == prod {
			out[len(out)-1][1] += take
		} else {
			out = append(out, [2]int64{prod, take})
		}
		rem1 -= take
		rem2 -= take
		if rem1 == 0 {
			i++
			if i < len(enc1) {
				rem1 = enc1[i][1]
			}
		}
		if rem2 == 0 {
			j++
			if j < len(enc2) {
				rem2 = enc2[j][1]
			}
		}
	}
	return out
}

func main() {
	var seed int64 = 1868
	var check int64
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	for round := 0; round < 100; round++ {
		enc1 := make([][2]int64, 20000)
		for i := range enc1 {
			enc1[i] = [2]int64{1 + next()%100, 5}
		}
		enc2 := make([][2]int64, 25000)
		for j := range enc2 {
			enc2[j] = [2]int64{1 + next()%100, 4}
		}
		got := rleProduct(enc1, enc2)
		check = (check*131 + int64(len(got))) % 1000000007
		for _, p := range got {
			check = (check*131 + p[0]) % 1000000007
			check = (check*131 + p[1]) % 1000000007
		}
	}
	fmt.Printf("100 rounds of 20000x25000 pairs: checksum %d\n", check)
}
