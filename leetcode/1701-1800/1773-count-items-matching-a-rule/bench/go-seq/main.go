// LeetCode #1773: Count Items Matching a Rule -- the bench in Go, mirroring
// count_matches.kara: the rule's key picking a field's place and the
// matching items counted.
package main

import (
	"fmt"
	"strings"
)

func countMatches(items [][]string, ruleKey string, ruleValue string) int32 {
	field := 2
	switch ruleKey {
	case "type":
		field = 0
	case "color":
		field = 1
	}
	var count int32
	for _, item := range items {
		if item[field] == ruleValue {
			count++
		}
	}
	return count
}

var seed int64 = 1773

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func randomWord() string {
	n := 1 + nextRandom()%3
	var b strings.Builder
	for i := int64(0); i < n; i++ {
		b.WriteByte(byte(97 + nextRandom()%3))
	}
	return b.String()
}

func main() {
	items := make([][]string, 10000)
	for i := range items {
		kind := randomWord()
		color := randomWord()
		name := randomWord()
		items[i] = []string{kind, color, name}
	}
	keys := []string{"type", "color", "name"}
	var check int64
	for call := int64(0); call < 6000; call++ {
		field := (check + call) % 3
		value := items[(check+call*7919)%10000][field]
		check = (check*31 + int64(countMatches(items, keys[field], value))) % 1000000007
	}
	fmt.Printf("6000 calls over 10000 items: checksum %d\n", check)
}
