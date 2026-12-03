// LeetCode #3234 -- a substring with z zeros needs at least z * z ones,
// so z * z + z <= n and no start has to look past about sqrt(n) zeros.
// From each start, the ends with exactly z zeros form one stretch
// between two zeros, and those long enough, z * z + z or more, all
// count. O(n sqrt(n))
package main

import "fmt"

func numberOfSubstrings(s []byte) int64 {
	n := int64(len(s))
	zeros := []int64{}
	for i := int64(0); i < n; i++ {
		if s[i] == '0' {
			zeros = append(zeros, i)
		}
	}
	m := int64(len(zeros))
	total := int64(0)
	k := int64(0)
	for i := int64(0); i < n; i++ {
		// zeros[k] is the first zero at or after i
		for k < m && zeros[k] < i {
			k++
		}
		for z := int64(0); z*z+z <= n; z++ {
			// ends with exactly z zeros run from lo to hi
			lo := i
			if z > 0 {
				lo = zeros[k+z-1]
			}
			hi := n - 1
			if k+z < m {
				hi = zeros[k+z] - 1
			}
			from := max(lo, i+z*z+z-1)
			if hi >= from {
				total += hi - from + 1
			}
			if k+z >= m {
				break
			}
		}
	}
	return total
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 3 strings of 40000 digits, the constraints' most, a 0 one time in
	// 2 to 50; all drawn before any is answered
	seed := int64(3234)
	strings := [][]byte{}
	for t := 0; t < 3; t++ {
		zeroIn := 2 + nextRandom(&seed)%49
		s := make([]byte, 40000)
		for i := range s {
			if nextRandom(&seed)%zeroIn == 0 {
				s[i] = '0'
			} else {
				s[i] = '1'
			}
		}
		strings = append(strings, s)
	}
	total := int64(0)
	check := int64(0)
	for _, s := range strings {
		count := numberOfSubstrings(s)
		total += count
		check = (check*31 + count%1000003) % 1000000007
	}
	fmt.Printf("3 strings of 40000 digits: substring sum %d, checksum %d\n", total, check)
}
