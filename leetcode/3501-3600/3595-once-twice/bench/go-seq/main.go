// Bench for LeetCode #3595: the star arm on
// 200 cases of n = 30000, generated in the
// loop: for case c the once value is
// -1500000000 + c, the twice value is
// 1500000000 - c, and 9999 thrice values
// i * 100003 - 500000000 + 17 * c for i in
// 0..9999 (a range disjoint from both
// exceptional values) are interleaved by
// thirds -- value(i), value(i + 3333 mod
// 9999), value(i + 6666 mod 9999) -- so the
// three copies of each thrice value sit a
// third of the array apart. Generation is
// inside the timed region for every
// implementation. The sink folds every
// answer pair as check = (check * 131 + 3)
// % 1000000007 and then, per value, check =
// (check * 131 + (value & 4294967295) %
// 1000000007) % 1000000007, and prints
// "200 cases: checksum N".

package main

import "fmt"

func toSigned32(pattern int64) int64 {
	if pattern >= 2147483648 {
		return pattern - 4294967296
	}
	return pattern
}

func onceTwice(nums []int64) []int64 {
	var ones, twos int64
	for _, x := range nums {
		u := x & 4294967295
		newOnes := (ones ^ u) &^ twos
		twos = (twos ^ u) &^ newOnes
		ones = newOnes
	}
	diff := ones | twos
	if diff == 0 {
		return []int64{0, 0}
	}
	var bit int64 = 1
	for diff&bit == 0 {
		bit <<= 1
	}
	aInOne := ones&bit != 0
	var ones0, twos0, ones1, twos1 int64
	for _, x := range nums {
		u := x & 4294967295
		if u&bit != 0 {
			newOnes := (ones1 ^ u) &^ twos1
			twos1 = (twos1 ^ u) &^ newOnes
			ones1 = newOnes
		} else {
			newOnes := (ones0 ^ u) &^ twos0
			twos0 = (twos0 ^ u) &^ newOnes
			ones0 = newOnes
		}
	}
	part0 := toSigned32(ones0 | twos0)
	part1 := toSigned32(ones1 | twos1)
	if aInOne {
		return []int64{part1, part0}
	}
	return []int64{part0, part1}
}

func value(i, c int64) int64 {
	return i*100003 - 500000000 + 17*c
}

func main() {
	var check int64
	for c := int64(0); c < 200; c++ {
		nums := []int64{
			-1500000000 + c,
			1500000000 - c,
			1500000000 - c,
		}
		for i := int64(0); i < 9999; i++ {
			nums = append(nums, value(i, c))
			nums = append(nums,
				value((i+3333)%9999, c))
			nums = append(nums,
				value((i+6666)%9999, c))
		}
		got := onceTwice(nums)
		check = (check*131 + 3) % 1000000007
		for _, v := range got {
			check = (check*131 +
				(v&4294967295)%1000000007) %
				1000000007
		}
	}
	fmt.Printf("200 cases: checksum %d\n", check)
}
