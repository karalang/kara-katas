// Bench for LeetCode #3648: the star arm's
// closed form -- ceil(n / (2k + 1)) *
// ceil(m / (2k + 1)) by ceiling division --
// answering 4000000 queries. Queries come
// from the LCG seeded 3648 (state = (state *
// 1103515245 + 12345) % 2147483648, draw =
// state / 65536): three draws a query give
// n and m in 1..1000 and k in 0..1000, the
// full constraint box, so both ceiling
// divisions do real work on every query and
// the serial LCG dependency keeps the loop
// from vectorizing away. The sink folds
// every answer as check = (check * 131 +
// ans) % 1000000007 and prints "4000000
// cases: checksum N".
//

package main

import "fmt"

func ceilDiv(a int64, b int64) int64 {
	return (a + b - 1) / b
}

func minSensors(n int64, m int64, k int64) int64 {
	width := 2*k + 1
	return ceilDiv(n, width) * ceilDiv(m, width)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3648
	var check int64 = 0
	for i := 0; i < 4000000; i++ {
		n := 1 + nextRandom(&seed)%1000
		m := 1 + nextRandom(&seed)%1000
		k := nextRandom(&seed) % 1001
		check = (check*131 + minSensors(n, m, k)) % 1000000007
	}
	fmt.Printf("4000000 cases: checksum %d\n", check)
}
