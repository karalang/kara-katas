// LeetCode #3474 bench -- Go: the star arm (all 'a',
// T windows written and marked fixed, an F window that
// still equals str2 broken at its rightmost unfixed
// byte) on 12 cases of n = 10000, m = 200, cycling
// three shapes so every branch does real work: all-F
// against all-'a' (every F window matches until a flip
// breaks it), alternating T/F against "ab" repeated
// (T windows written, F windows mismatching at once),
// and all-T against all-'a' (every window written).
// The checksum folds in each answer's length and bytes.
package main

import "fmt"

func generateString(str1, str2 []byte) []byte {
	n, m := len(str1), len(str2)
	ans := make([]byte, n+m-1)
	fixed := make([]bool, n+m-1)
	for i := range ans {
		ans[i] = 'a'
	}
	for i := 0; i < n; i++ {
		if str1[i] == 'T' {
			for j := 0; j < m; j++ {
				if fixed[i+j] && ans[i+j] != str2[j] {
					return nil
				}
				ans[i+j] = str2[j]
				fixed[i+j] = true
			}
		}
	}
	for i := 0; i < n; i++ {
		if str1[i] == 'F' {
			same := true
			for j := 0; j < m; j++ {
				if ans[i+j] != str2[j] {
					same = false
					break
				}
			}
			if same {
				flipped := false
				for j := i + m - 1; j >= i; j-- {
					if !fixed[j] {
						ans[j] = 'b'
						flipped = true
						break
					}
				}
				if !flipped {
					return nil
				}
			}
		}
	}
	return ans
}

func foldAnswer(check int64, ans []byte) int64 {
	c := (check*131 + int64(len(ans))) % 1000000007
	for _, b := range ans {
		c = (c*131 + int64(b)) % 1000000007
	}
	return c
}

func repeat(pair string, times int) []byte {
	out := make([]byte, 0, len(pair)*times)
	for i := 0; i < times; i++ {
		out = append(out, pair...)
	}
	return out
}

func main() {
	var check int64
	for c := 0; c < 12; c++ {
		var str1, str2 []byte
		switch c % 3 {
		case 0:
			str1 = repeat("F", 10000)
			str2 = repeat("a", 200)
		case 1:
			str1 = repeat("TF", 5000)
			str2 = repeat("ab", 100)
		default:
			str1 = repeat("T", 10000)
			str2 = repeat("a", 200)
		}
		check = foldAnswer(check, generateString(str1, str2))
	}
	fmt.Printf("12 cases: checksum %d\n", check)
}
