// Bench for LeetCode #3589: the star arm (sieve to the
// largest value, prime positions and values,
// a sliding window over the prime subsequence
// held by two monotonic deques, and gap-prefix
// contributions per last prime) on 20 cases of
// n = 50000 (the constraint ceiling) with
// k = 2000, generated in the loop from the LCG
// (seed 3589, continuing across cases): each
// value combines two draws as (hi * 32768 +
// lo) % 50000 + 1, so about a tenth of the
// values are prime and the k = 2000 window over
// their values keeps advancing. Generation is
// inside the timed region for every
// implementation, and so is the sieve inside
// count_prime_gap_balanced, which runs once
// per case. The sink folds every answer as
// check = (check * 131 + got) % 1000000007
// and prints "20 cases: checksum N". Untested: no Go
// toolchain.

package main

import "fmt"

func sieve(maxv int64) []bool {
	isPrime := make([]bool, maxv+1)
	for i := range isPrime {
		isPrime[i] = true
	}
	isPrime[0] = false
	if maxv >= 1 {
		isPrime[1] = false
	}
	for i := int64(2); i*i <= maxv; i++ {
		if isPrime[i] {
			for j := i * i; j <= maxv; j += i {
				isPrime[j] = false
			}
		}
	}
	return isPrime
}

func countPrimeGapBalanced(nums []int64,
	k int64) int64 {
	if len(nums) < 2 || k < 0 {
		return 0
	}
	maxv := int64(2)
	for _, x := range nums {
		if x > maxv {
			maxv = x
		}
	}
	isPrime := sieve(maxv)
	var pos []int64
	var val []int64
	for i, x := range nums {
		if x >= 2 && isPrime[x] {
			pos = append(pos, int64(i))
			val = append(val, x)
		}
	}
	m := int64(len(pos))
	if m < 2 {
		return 0
	}
	pref := []int64{0}
	for i := int64(0); i < m; i++ {
		prev := int64(-1)
		if i > 0 {
			prev = pos[i-1]
		}
		pref = append(pref,
			pref[i]+pos[i]-prev)
	}
	var minDq []int64
	var maxDq []int64
	var minHead, maxHead int64
	var left, ans int64
	for r := int64(0); r < m; r++ {
		for int64(len(minDq)) > minHead &&
			val[minDq[len(minDq)-1]] >= val[r] {
			minDq = minDq[:len(minDq)-1]
		}
		minDq = append(minDq, r)
		for int64(len(maxDq)) > maxHead &&
			val[maxDq[len(maxDq)-1]] <= val[r] {
			maxDq = maxDq[:len(maxDq)-1]
		}
		maxDq = append(maxDq, r)
		for val[maxDq[maxHead]]-
			val[minDq[minHead]] > k {
			if minDq[minHead] == left {
				minHead++
			}
			if maxDq[maxHead] == left {
				maxHead++
			}
			left++
		}
		if r >= 1 && left <= r-1 {
			next := int64(len(nums))
			if r+1 < m {
				next = pos[r+1]
			}
			ans += (next - pos[r]) *
				(pref[r] - pref[left])
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) %
		2147483648
	return *seed / 65536
}

func main() {
	seed := int64(3589)
	var check int64
	for c := 0; c < 20; c++ {
		var nums []int64
		for i := 0; i < 50000; i++ {
			hi := nextRandom(&seed)
			lo := nextRandom(&seed)
			nums = append(nums,
				(hi*32768+lo)%50000+1)
		}
		got := countPrimeGapBalanced(nums, 2000)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("20 cases: checksum %d\n", check)
}
