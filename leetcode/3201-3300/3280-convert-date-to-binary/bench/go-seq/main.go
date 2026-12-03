// LeetCode #3280 -- the bench, in Go, the same as date.kara: split the
// date at its dashes, parse each part, write each in binary with
// strconv.FormatInt in base 2, and join them with dashes again.
package main

import (
	"fmt"
	"strconv"
	"strings"
)

func convertDateToBinary(date string) string {
	pieces := strings.Split(date, "-")
	parts := make([]string, 0, len(pieces))
	for _, part := range pieces {
		v, _ := strconv.ParseInt(part, 10, 64)
		parts = append(parts, strconv.FormatInt(v, 2))
	}
	return strings.Join(parts, "-")
}

func daysIn(year, month int64) int64 {
	if month == 2 {
		if year%4 == 0 && (year%100 != 0 || year%400 == 0) {
			return 29
		}
		return 28
	}
	if month == 4 || month == 6 || month == 9 || month == 11 {
		return 30
	}
	return 31
}

func main() {
	// every valid date from 1900-01-01 to 2100-12-31, the constraints'
	// range, written out before any is converted, then converted 40
	// times over
	dates := []string{}
	for year := int64(1900); year < 2101; year++ {
		for month := int64(1); month < 13; month++ {
			for day := int64(1); day <= daysIn(year, month); day++ {
				dates = append(dates, fmt.Sprintf("%d-%02d-%02d", year, month, day))
			}
		}
	}
	var length, check int64
	for round := 0; round < 40; round++ {
		for _, date := range dates {
			answer := convertDateToBinary(date)
			length += int64(len(answer))
			check = (check*131 + int64(answer[len(answer)-1]) + int64(len(answer))) % 1000000007
		}
	}
	fmt.Printf("%d dates, 40 rounds: answer length %d, checksum %d\n", len(dates), length, check)
}
