// LeetCode #1772 bench -- Go: the star arm (map counts and
// last-seen response, sort.SliceStable on count descending) on
// 10 rounds of 50000 responses of 6 words over 1000 features; words
// are noise 1 time in 10, else a feature skewed toward low indices
// (t*t/1000), all from the LCG.
package main

import (
	"fmt"
	"sort"
	"strings"
)

func sortFeatures(features, responses []string) []string {
	counts := make(map[string]int, len(features))
	for _, f := range features {
		counts[f] = 0
	}
	lastSeen := make(map[string]int, len(features))
	for r, response := range responses {
		for _, w := range strings.Split(response, " ") {
			if _, ok := counts[w]; ok && lastSeen[w] != r+1 {
				lastSeen[w] = r + 1
				counts[w]++
			}
		}
	}
	out := make([]string, len(features))
	copy(out, features)
	sort.SliceStable(out, func(a, b int) bool {
		return counts[out[a]] > counts[out[b]]
	})
	return out
}

func featureName(i int) string {
	return string([]byte{
		'f',
		byte('a' + i/676),
		byte('a' + (i/26)%26),
		byte('a' + i%26),
	})
}

var noise = []string{"the", "like", "wow", "very", "cool"}

func main() {
	features := make([]string, 1000)
	for i := range features {
		features[i] = featureName(i)
	}
	var seed int64 = 1772
	var check int64
	for round := 0; round < 10; round++ {
		responses := make([]string, 0, 50000)
		for r := 0; r < 50000; r++ {
			words := make([]string, 0, 6)
			for j := 0; j < 6; j++ {
				seed = (seed*1103515245 + 12345) % 2147483648
				d := seed / 65536
				if d%10 == 0 {
					words = append(words, noise[(d/10)%5])
				} else {
					t := (d / 10) % 1000
					words = append(words, features[t*t/1000])
				}
			}
			responses = append(responses, strings.Join(words, " "))
		}
		ans := sortFeatures(features, responses)
		check = (check*131 + int64(len(ans)) + 2) % 1000000007
		for _, name := range ans {
			idx := ((int64(name[1])-97)*26+(int64(name[2])-97))*26 +
				(int64(name[3]) - 97)
			check = (check*131 + idx + 2) % 1000000007
		}
	}
	fmt.Printf("10 rounds of 50000 responses, 1000 features: checksum %d\n", check)
}
