// Bench for LeetCode #3687: the star arm on
// 20000 cases generated in the loop. The LCG
// seeded 3687 -- state = (state * 1103515245 +
// 12345) % 2147483648 -- continues across
// cases, and each case is 100 elements, each
// element state % 30 + 1 after one LCG step, so
// values span 1..30 and every fee tier is hit
// often. Each case's total late fee -- 1 for a
// 1-day book, 2 per day for 2..5 days, 3 per
// day above 5 -- folds into the sink as check =
// (check * 131 + total) % 1000000007.
// Generation is inside the timed region for
// every implementation. Prints "20000 cases:
// checksum N".
//

package main

import "fmt"

func main() {
	state := int64(3687)
	var check int64
	for c := 0; c < 20000; c++ {
		days := make([]int64, 0, 100)
		for i := 0; i < 100; i++ {
			state = (state*1103515245 +
				12345) % 2147483648
			days = append(days,
				state%30+1)
		}
		var total int64
		for _, d := range days {
			if d == 1 {
				total += 1
			} else if d >= 2 && d <= 5 {
				total += 2 * d
			} else if d > 5 {
				total += 3 * d
			}
		}
		check = (check*131 + total) %
			1000000007
	}
	fmt.Printf("20000 cases: checksum %d\n",
		check)
}
