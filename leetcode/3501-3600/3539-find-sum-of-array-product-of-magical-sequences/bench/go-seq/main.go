// LeetCode #3539 bench -- Go: the star
// arm (iterative DP over index
// positions with used / bits / carry
// state, Pascal binomial coefficients
// and repeated-multiplication powers)
// on 16 cases at the constraint maximum
// m = 30, n = 50, with k in 12..=18
// drawn per case. Each case draws k
// first, then 50 values in 1..=10^8
// from the LCG (seed 3539, two draws
// per value). Generation is inside the
// timed region. The checksum folds in
// every answer as
// check = (check * 131 + x) % 1000000007.
package main

import "fmt"

const mod int64 = 1000000007

func magicalSum(m, k int64, nums []int64) int64 {
	if m < 0 || k < 0 || k > m {
		return 0
	}
	if m == 0 {
		return 1
	}
	width := m + 1
	comb := make([]int64, width*width)
	for a := int64(0); a < width; a++ {
		comb[a*width] = 1
		comb[a*width+a] = 1
		for b := int64(1); b < a; b++ {
			s := comb[(a-1)*width+b-1] +
				comb[(a-1)*width+b]
			if s >= mod {
				s -= mod
			}
			comb[a*width+b] = s
		}
	}
	tdim := m/2 + 1
	size := width * (k + 1) * tdim
	dp := make([]int64, size)
	nd := make([]int64, size)
	dp[0] = 1
	positions := int64(len(nums))
	for rest := m; rest > 0; rest /= 2 {
		positions++
	}
	for pos := int64(0); pos < positions; pos++ {
		for i := range nd {
			nd[i] = 0
		}
		pw := make([]int64, width)
		for c := range pw {
			pw[c] = 1
		}
		if pos < int64(len(nums)) {
			for c := int64(1); c < width; c++ {
				pw[c] = pw[c-1] *
					(nums[pos] % mod) % mod
			}
		}
		wgt := make([]int64, width*width)
		for used := int64(0); used < width; used++ {
			for c := int64(0); c < width-used; c++ {
				wgt[used*width+c] =
					comb[(used+c)*width+c] *
						pw[c] % mod
			}
		}
		for used := int64(0); used < width; used++ {
			maxC := int64(0)
			if pos < int64(len(nums)) {
				maxC = m - used
			}
			bmax := k
			if used < bmax {
				bmax = used
			}
			for bits := int64(0); bits <= bmax; bits++ {
				tmax := m / 2
				if used-bits < tmax {
					tmax = used - bits
				}
				for carry := int64(0); carry <= tmax; carry++ {
					v := dp[(used*(k+1)+bits)*tdim+carry]
					if v == 0 {
						continue
					}
					for c := int64(0); c <= maxC; c++ {
						tot := c + carry
						nbits := bits + tot%2
						if nbits > k {
							continue
						}
						id := ((used+c)*(k+1)+nbits)*tdim + tot/2
						nv := nd[id] +
							v*wgt[used*width+c]%mod
						if nv >= mod {
							nv -= mod
						}
						nd[id] = nv
					}
				}
			}
		}
		dp, nd = nd, dp
	}
	return dp[(m*(k+1)+k)*tdim]
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3539
	var check int64 = 0
	for tc := 0; tc < 16; tc++ {
		k := 12 + nextRandom(&seed)%7
		nums := make([]int64, 0, 50)
		for i := 0; i < 50; i++ {
			hi := nextRandom(&seed)
			lo := nextRandom(&seed)
			nums = append(nums,
				1+(hi*32768+lo)%100000000)
		}
		check = (check*131 +
			magicalSum(30, k, nums)) % mod
	}
	fmt.Printf("16 cases: checksum %d\n", check)
}
