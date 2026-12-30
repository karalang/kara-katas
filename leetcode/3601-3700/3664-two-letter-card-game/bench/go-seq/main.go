// Bench for LeetCode #3664: the star arm on
// 2000 decks of 100 cards generated in the
// loop. The LCG seeded 3664 -- state = (state
// * 1103515245 + 12345) % 2147483648 --
// continues across decks; each deck draws x
// uniform over 'a'..'j', then 100 cards with
// both letters uniform over 'a'..'j', so
// about a fifth of the cards are relevant and
// the counting pass, the two ten-slot tables
// and the wildcard-split loop all do real
// work on every deck. Generation is inside
// the timed region for every implementation.
// The sink folds every answer as check =
// (check * 131 + answer) % 1000000007 and
// prints "2000 cases: checksum N".

package main

import "fmt"

func groupPairs(counts []int64, extra int64) int64 {
	total := extra
	biggest := extra
	for _, c := range counts {
		total += c
		if c > biggest {
			biggest = c
		}
	}
	half := total / 2
	rest := total - biggest
	if half < rest {
		return half
	}
	return rest
}

func score(cards []string, x byte) int64 {
	left := make([]int64, 10)
	right := make([]int64, 10)
	var both int64
	for _, card := range cards {
		a := card[0]
		b := card[1]
		if a == x && b == x {
			both++
		} else if a == x {
			left[b-'a']++
		} else if b == x {
			right[a-'a']++
		}
	}
	var best int64
	for k := int64(0); k <= both; k++ {
		total := groupPairs(left, k) +
			groupPairs(right, both-k)
		if total > best {
			best = total
		}
	}
	return best
}

func main() {
	state := int64(3664)
	var check int64
	for c := 0; c < 2000; c++ {
		state = (state*1103515245 + 12345) %
			2147483648
		x := byte('a' + state%10)
		cards := make([]string, 0, 100)
		for i := 0; i < 100; i++ {
			state = (state*1103515245 +
				12345) % 2147483648
			a := state % 10
			state = (state*1103515245 +
				12345) % 2147483648
			b := state % 10
			cards = append(cards,
				string([]byte{
					byte('a' + a),
					byte('a' + b),
				}))
		}
		ans := score(cards, x)
		check = (check*131 + ans) % 1000000007
	}
	fmt.Printf("2000 cases: checksum %d\n",
		check)
}
