// LeetCode #3222 -- count the turns: a turn takes exactly one 75 and
// four 10s, the only way to make 115, so the game lasts min(x, y / 4)
// turns, and Alice, who moves first, wins when that count is odd. O(1)
package main

import "fmt"

func losingPlayer(x, y int64) string {
	turns := min(x, y/4)
	if turns%2 == 1 {
		return "Alice"
	}
	return "Bob"
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(3222)
	type game struct{ x, y int64 }
	games := make([]game, 0, 100000)
	for i := 0; i < 100000; i++ {
		x := 1 + nextRandom(&seed)%100
		y := 1 + nextRandom(&seed)%100
		games = append(games, game{x, y})
	}
	var alice, check int64
	for r := 0; r < 250; r++ {
		for _, g := range games {
			name := losingPlayer(g.x, g.y)
			if name == "Alice" {
				alice++
			}
			check = (check*31 + int64(len(name))) % 1000000007
		}
	}
	fmt.Printf("100000 games, 250 rounds: Alice wins %d, checksum %d\n", alice, check)
}
