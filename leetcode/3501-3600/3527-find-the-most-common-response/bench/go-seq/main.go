// LeetCode #3527 bench -- Go: the star
// arm (a set per day deduplicating, a map
// counting days per word) on 20 surveys
// of 1000 days x 100 responses, words
// drawn from a 32-word pool by the LCG
// (seed 3527). Generation is inside the
// timed region. The checksum folds in
// each survey's answer characters, then
// its length.
package main

import "fmt"

func findCommonResponse(responses [][]string) string {
	counts := map[string]int64{}
	for _, day := range responses {
		seen := map[string]bool{}
		for _, word := range day {
			if !seen[word] {
				seen[word] = true
				counts[word]++
			}
		}
	}
	best := ""
	var bestCount int64
	for word, count := range counts {
		if count > bestCount ||
			(count == bestCount && word < best) {
			best = word
			bestCount = count
		}
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

var pool = []string{
	"bad", "good", "great", "notsure",
	"ok", "fine", "poor", "meh",
	"awesome", "awful", "decent",
	"superb", "terrible", "average",
	"lovely", "dreadful", "pleasant",
	"horrible", "nice", "nasty",
	"happy", "sad", "glad", "sorry",
	"perfect", "broken", "smooth",
	"rough", "bright", "gloomy",
	"calm", "wild",
}

func foldAnswer(check int64, answer string) int64 {
	folded := check
	for _, ch := range answer {
		folded = (folded*131 + int64(ch)) % 1000000007
	}
	return (folded*131 + int64(len(answer))) % 1000000007
}

func main() {
	var seed int64 = 3527
	var check int64
	for survey := 0; survey < 20; survey++ {
		responses := make([][]string, 0, 1000)
		for day := 0; day < 1000; day++ {
			entries := make([]string, 0, 100)
			for entry := 0; entry < 100; entry++ {
				pick := nextRandom(&seed) % 32
				entries = append(entries, pool[pick])
			}
			responses = append(responses, entries)
		}
		check = foldAnswer(check,
			findCommonResponse(responses))
	}
	fmt.Printf("20 surveys: checksum %d\n", check)
}
