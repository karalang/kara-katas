package main

import "fmt"

func getLucky(s string, k int64) int64 {
	sum := int64(0)
	for i := 0; i < len(s); i++ {
		p := int64(s[i]-'a') + 1
		sum += p/10 + p%10
	}
	for t := int64(1); t < k; t++ {
		next := int64(0)
		for sum > 0 {
			next += sum % 10
			sum /= 10
		}
		sum = next
	}
	return sum
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(1945)
	words := make([]string, 0, 10)
	for w := 0; w < 10; w++ {
		b := make([]byte, 0, 100)
		for i := 0; i < 100; i++ {
			b = append(b, byte('a'+nextRandom(&seed)%26))
		}
		words = append(words, string(b))
	}
	check := int64(0)
	for i := 0; i < 1000000; i++ {
		check = (check*31 + getLucky(words[check%10], 1+check%10) + 1) % 1000000007
	}
	fmt.Printf("1000000 calls: checksum %d\n", check)
}
