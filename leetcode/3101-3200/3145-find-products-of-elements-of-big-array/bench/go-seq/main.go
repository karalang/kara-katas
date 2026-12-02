// LeetCode #3145 -- the ★ arm in Go: a product of powers of two is 2 to
// the sum of their exponents; the sum over the first k elements comes
// from the numbers below n, found by binary search on their set bits,
// plus the lowest bits of n itself.
package main

import "fmt"

func below(n int64) (int64, int64) {
	bits := int64(0)
	positions := int64(0)
	for b := int64(0); b < 50; b++ {
		run := int64(1) << b
		set := (n>>(b+1))*run + max(n%(2*run)-run, 0)
		bits += set
		positions += set * b
	}
	return bits, positions
}

func exponentSum(k int64) int64 {
	low, high := int64(0), int64(1)<<50
	for low < high {
		mid := (low + high + 1) / 2
		if bits, _ := below(mid); bits <= k {
			low = mid
		} else {
			high = mid - 1
		}
	}
	bits, sum := below(low)
	left := k - bits
	for b := int64(0); left > 0; b++ {
		if (low>>b)&1 == 1 {
			sum += b
			left--
		}
	}
	return sum
}

func powerOfTwo(exponent, modulus int64) int64 {
	result := 1 % modulus
	base := 2 % modulus
	e := exponent
	for e > 0 {
		if e%2 == 1 {
			result = result * base % modulus
		}
		base = base * base % modulus
		e /= 2
	}
	return result
}

func findProductsOfElements(queries [][3]int64) []int64 {
	out := make([]int64, len(queries))
	for i, q := range queries {
		out[i] = powerOfTwo(exponentSum(q[1]+1)-exponentSum(q[0]), q[2])
	}
	return out
}

var seed int64 = 3145

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func draw(top int64) int64 {
	value := int64(0)
	for i := 0; i < 4; i++ {
		value = value*32768 + nextRandom()
	}
	return value % top
}

func main() {
	far := int64(1000000000000000)
	batches := [][][3]int64{}
	for t := 0; t < 4; t++ {
		queries := make([][3]int64, 500)
		for q := range queries {
			from := draw(far + 1)
			to := min(from+draw(far), far)
			queries[q] = [3]int64{from, to, 1 + draw(100000)}
		}
		batches = append(batches, queries)
	}
	check := int64(0)
	for r := 0; r < 2; r++ {
		for _, queries := range batches {
			for _, a := range findProductsOfElements(queries) {
				check = (check*31 + a) % 1000000007
			}
		}
	}
	fmt.Printf("4 batches of 500 queries, 2 rounds: checksum %d\n", check)
}
