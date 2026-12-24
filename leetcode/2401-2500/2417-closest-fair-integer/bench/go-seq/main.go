// LeetCode #2417 bench -- Go: the star arm (constructive digit
// search) on 200000 random cases from the LCG, n in
// 1..1000000000 (the full constraint range).
package main

import "fmt"

func smallestFair(length int64) int64 {
	half := length / 2
	value := int64(1)
	for i := int64(0); i < half; i++ {
		value *= 10
	}
	for i := int64(0); i < half-1; i++ {
		value = value*10 + 1
	}
	return value
}

// build returns the built number, or -1 when no completion balances.
func build(digits []int64, pos int64, tight bool, odds, evens, value int64) int64 {
	length := int64(len(digits))
	half := length / 2
	if odds > half || evens > half {
		return -1
	}
	if pos == length {
		if odds == evens {
			return value
		}
		return -1
	}
	start := int64(0)
	if tight {
		start = digits[pos]
	}
	for d := start; d < 10; d++ {
		if pos == 0 && d == 0 {
			continue
		}
		found := build(digits, pos+1, tight && d == digits[pos],
			odds+d%2, evens+(1-d%2), value*10+d)
		if found >= 0 {
			return found
		}
	}
	return -1
}

func closestFair(n int64) int64 {
	var digits []int64
	t := n
	for t > 0 {
		digits = append(digits, t%10)
		t /= 10
	}
	for i, j := 0, len(digits)-1; i < j; i, j = i+1, j-1 {
		digits[i], digits[j] = digits[j], digits[i]
	}
	length := int64(len(digits))
	if length%2 == 1 {
		return smallestFair(length + 1)
	}
	found := build(digits, 0, true, 0, 0, 0)
	if found >= 0 {
		return found
	}
	return smallestFair(length + 2)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2417
	var check int64
	for c := 0; c < 200000; c++ {
		n := 1 + nextRandom(&seed)%1000000000
		got := closestFair(n)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("200000 random cases: checksum %d\n", check)
}
