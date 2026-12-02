// LeetCode #2678: Number of Senior Citizens -- benchmark. The ★ arm's
// count: the two age digits of each record read from its bytes, and the
// records over 60 counted. The same workload as seniors.kara.
package main

import "fmt"

func countSeniors(details []string) int64 {
	var count int64
	for _, d := range details {
		age := int64(d[11]-'0')*10 + int64(d[12]-'0')
		if age > 60 {
			count++
		}
	}
	return count
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func place(seed *int64, n int64) int64 {
	a := nextRandom(seed)
	b := nextRandom(seed)
	return (a*32768 + b) % n
}

func record(seed *int64, i int64, age int64) string {
	phone := fmt.Sprintf("%05d%05d", nextRandom(seed)%100000, i%100000)
	gender := []string{"M", "F", "O"}[nextRandom(seed)%3]
	return fmt.Sprintf("%s%s%02d%02d", phone, gender, age, i%100)
}

func main() {
	var n int64 = 200000
	var seed int64 = 2678
	details := make([]string, 0, n)
	for i := int64(0); i < n; i++ {
		age := nextRandom(&seed) % 100
		details = append(details, record(&seed, i, age))
	}
	var check int64
	for pass := int64(0); pass < 200; pass++ {
		for j := 0; j < 1000; j++ {
			k := place(&seed, n)
			age := nextRandom(&seed) % 100
			details[k] = record(&seed, k, age)
		}
		check = (check*1009 + countSeniors(details) + pass) % 1000000007
	}
	fmt.Printf("200 passes over 200000 records: checksum %d\n", check)
}
