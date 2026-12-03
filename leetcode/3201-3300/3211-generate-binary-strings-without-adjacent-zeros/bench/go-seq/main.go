// Mirror of strings.kara (the ★ arm) and its bench.
package main

import "fmt"

func extend(n int, prefix *[]byte, found *[]string) {
	if len(*prefix) == n {
		*found = append(*found, string(*prefix))
		return
	}
	if !(len(*prefix) > 0 && (*prefix)[len(*prefix)-1] == '0') {
		*prefix = append(*prefix, '0')
		extend(n, prefix, found)
		*prefix = (*prefix)[:len(*prefix)-1]
	}
	*prefix = append(*prefix, '1')
	extend(n, prefix, found)
	*prefix = (*prefix)[:len(*prefix)-1]
}

func validStrings(n int) []string {
	var found []string
	var prefix []byte
	extend(n, &prefix, &found)
	return found
}

func main() {
	var total, check int64
	for r := 0; r < 1200; r++ {
		strs := validStrings(18)
		at := r % 18
		var letters int64
		for _, s := range strs {
			letters += int64(s[at])
		}
		total += int64(len(strs))
		check = (check*31 + letters) % 1000000007
	}
	fmt.Printf("n = 18, 1200 rounds: string sum %d, checksum %d\n", total, check)
}
