// Mirror of height.kara (the ★ arm) and its bench.
package main

import "fmt"

func build(first, second int64) int64 {
	have := [2]int64{first, second}
	row := int64(1)
	for have[(row-1)%2] >= row {
		have[(row-1)%2] -= row
		row++
	}
	return row - 1
}

func maxHeightOfTriangle(red, blue int64) int64 {
	return max(build(red, blue), build(blue, red))
}

func main() {
	var total, check int64
	for round := 0; round < 2; round++ {
		for red := int64(1); red <= 650; red++ {
			for blue := int64(1); blue <= 650; blue++ {
				h := maxHeightOfTriangle(red, blue)
				total += h
				check = (check*31 + h) % 1000000007
			}
		}
	}
	fmt.Printf("every pair of 1 to 650 balls, 2 rounds: height sum %d, checksum %d\n", total, check)
}
