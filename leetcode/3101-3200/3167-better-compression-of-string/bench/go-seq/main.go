// Mirror of better.kara's bench (the ★ arm).
package main

import (
	"fmt"
	"strconv"
	"strings"
)

var seed int64 = 3167

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func betterCompression(compressed string) string {
	var tally [26]int64
	letter := 0
	var count int64
	for i := 0; i < len(compressed); i++ {
		b := compressed[i]
		if b >= 'a' && b <= 'z' {
			tally[letter] += count
			letter = int(b - 'a')
			count = 0
		} else {
			count = count*10 + int64(b-'0')
		}
	}
	tally[letter] += count
	var better strings.Builder
	for i := 0; i < 26; i++ {
		if tally[i] > 0 {
			better.WriteByte(byte('a' + i))
			better.WriteString(strconv.FormatInt(tally[i], 10))
		}
	}
	return better.String()
}

func main() {
	texts := make([]string, 0, 40)
	for t := int64(0); t < 40; t++ {
		letters := 1 + (t*7)%26
		var text strings.Builder
		for {
			letter := byte('a' + nextRandom()%letters)
			count := 1 + nextRandom()%10000
			piece := string(letter) + strconv.FormatInt(count, 10)
			if text.Len()+len(piece) > 60000 {
				break
			}
			text.WriteString(piece)
		}
		texts = append(texts, text.String())
	}
	var total, check int64
	for r := 0; r < 20; r++ {
		for _, text := range texts {
			better := betterCompression(text)
			total += int64(len(better))
			for i := 0; i < len(better); i++ {
				check = (check*31 + int64(better[i])) % 1000000007
			}
		}
	}
	fmt.Printf("40 texts of 60000 characters, 20 rounds: %d characters, checksum %d\n", total, check)
}
