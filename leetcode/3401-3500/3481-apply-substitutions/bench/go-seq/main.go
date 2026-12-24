// LeetCode #3481 bench -- Go: the star arm (memoised
// depth-first expansion through a cache map) on 5000
// copies of the doubling chain: ten keys A..J with
// A = "ab" and each later value "%prev%%prev%", text
// every key's placeholder joined by '_', so each
// result is 2055 chars (segment lengths 2, 4, ...,
// 1024 plus 9 separators). The replacements and text
// are rebuilt inside the timed region for every case;
// the checksum folds in each result's length and then
// each byte.
package main

import (
	"fmt"
	"strings"
)

func expandKey(key string, raw, cache map[string]string) string {
	if hit, ok := cache[key]; ok {
		return hit
	}
	value := raw[key]
	var out strings.Builder
	for i := 0; i < len(value); {
		if value[i] == '%' {
			out.WriteString(expandKey(value[i+1:i+2], raw, cache))
			i += 3
		} else {
			out.WriteByte(value[i])
			i++
		}
	}
	cache[key] = out.String()
	return cache[key]
}

func applySubstitutions(replacements [][]string, text string) string {
	raw := make(map[string]string, len(replacements))
	for _, r := range replacements {
		raw[r[0]] = r[1]
	}
	cache := make(map[string]string)
	var out strings.Builder
	for i := 0; i < len(text); {
		if text[i] == '%' {
			out.WriteString(expandKey(text[i+1:i+2], raw, cache))
			i += 3
		} else {
			out.WriteByte(text[i])
			i++
		}
	}
	return out.String()
}

func buildCase() ([][]string, string) {
	keys := "ABCDEFGHIJ"
	replacements := [][]string{{"A", "ab"}}
	for i := 1; i < 10; i++ {
		replacements = append(replacements, []string{
			keys[i : i+1],
			"%" + keys[i-1:i] + "%%" + keys[i-1:i] + "%",
		})
	}
	parts := make([]string, 10)
	for i := 0; i < 10; i++ {
		parts[i] = "%" + keys[i:i+1] + "%"
	}
	return replacements, strings.Join(parts, "_")
}

func main() {
	var check int64
	for c := 0; c < 5000; c++ {
		replacements, text := buildCase()
		got := applySubstitutions(replacements, text)
		check = (check*131 + int64(len(got))) % 1000000007
		for i := 0; i < len(got); i++ {
			check = (check*131 + int64(got[i])) % 1000000007
		}
	}
	fmt.Printf("5000 cases: checksum %d\n", check)
}
