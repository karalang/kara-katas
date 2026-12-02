// LeetCode #2566 bench, Go: the ★ arm (the first digit that is not 9
// raised to 9, the first digit lowered to 0, both read off the decimal
// text) over 300000 numbers, 10 passes.
package main

import (
	"fmt"
	"strconv"
)

var seed int64 = 2566

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wideRandom() int64 {
	hi := nextRandom()
	return hi*32768 + nextRandom()
}

func remapped(text string, from, to byte) int64 {
	var value int64
	for i := 0; i < len(text); i++ {
		d := text[i]
		if d == from {
			d = to
		}
		value = value*10 + int64(d-'0')
	}
	return value
}

func minMaxDifference(num int64) int64 {
	text := strconv.FormatInt(num, 10)
	high := num
	for i := 0; i < len(text); i++ {
		if text[i] != '9' {
			high = remapped(text, text[i], '9')
			break
		}
	}
	return high - remapped(text, text[0], '0')
}

func main() {
	nums := make([]int64, 300000)
	for i := range nums {
		nums[i] = wideRandom()%100000000 + 1
	}
	n := int64(len(nums))
	var check int64
	for pass := int64(0); pass < 10; pass++ {
		for k := 0; k < 3000; k++ {
			at := wideRandom() % n
			nums[at] = wideRandom()%100000000 + 1
		}
		start := check % n
		for i := int64(0); i < n; i++ {
			v := minMaxDifference(nums[(start+i)%n])
			check = (check*31 + v + pass) % 1000000007
		}
	}
	fmt.Printf("10 passes over 300000 numbers: checksum %d\n", check)
}
