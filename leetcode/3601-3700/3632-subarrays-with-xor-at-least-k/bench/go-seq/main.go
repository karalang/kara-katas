// Bench for LeetCode #3632: the star
// arm on 10 queries, each an array of
// 20000 values (a fifth of the
// constraint ceiling, scaled down
// because the trie walk is 62 node
// steps per element) generated in the
// loop from the LCG seeded 3632 --
// state = (state * 1103515245 +
// 12345) % 2147483648, draw = state /
// 65536 -- continuing across queries.
// Each query first draws its k, then
// its values, every one of them (draw
// * 32768 + draw) % 1000000000 from
// two draws, so k and the values span
// the full constraint range.
// Generation is inside the timed
// region for every implementation.
// The sink folds every answer as
// check = (check * 131 + got %
// 1000000007) % 1000000007, reducing
// got first because answers run near
// 10^8, and prints "10 cases:
// checksum N".

package main

import "fmt"

func trieInsert(child0, child1, cnt []int64,
	value int64) ([]int64, []int64, []int64) {
	var node int64
	cnt[node]++
	for b := int64(30); b >= 0; b-- {
		bit := (value >> b) & 1
		if bit == 0 {
			if child0[node] == -1 {
				child0[node] = int64(len(cnt))
				child0 = append(child0, -1)
				child1 = append(child1, -1)
				cnt = append(cnt, 0)
			}
			node = child0[node]
		} else {
			if child1[node] == -1 {
				child1[node] = int64(len(cnt))
				child0 = append(child0, -1)
				child1 = append(child1, -1)
				cnt = append(cnt, 0)
			}
			node = child1[node]
		}
		cnt[node]++
	}
	return child0, child1, cnt
}

func trieQuery(child0, child1, cnt []int64,
	pref, k int64) int64 {
	var node int64
	var total int64
	for b := int64(30); b >= 0 && node != -1; b-- {
		pb := (pref >> b) & 1
		kb := (k >> b) & 1
		if kb == 0 {
			var greater int64
			if pb == 0 {
				greater = child1[node]
			} else {
				greater = child0[node]
			}
			if greater != -1 {
				total += cnt[greater]
			}
			if pb == 0 {
				node = child0[node]
			} else {
				node = child1[node]
			}
		} else {
			if pb == 0 {
				node = child1[node]
			} else {
				node = child0[node]
			}
		}
	}
	if node != -1 {
		total += cnt[node]
	}
	return total
}

func countXorSubarrays(nums []int64,
	k int64) int64 {
	child0 := []int64{-1}
	child1 := []int64{-1}
	cnt := []int64{0}
	child0, child1, cnt = trieInsert(
		child0, child1, cnt, 0)
	var pref int64
	var ans int64
	for _, v := range nums {
		pref = pref ^ v
		ans += trieQuery(child0, child1,
			cnt, pref, k)
		child0, child1, cnt = trieInsert(
			child0, child1, cnt, pref)
	}
	return ans
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func drawValue(state *int64) int64 {
	hi := nextRandom(state)
	lo := nextRandom(state)
	return (hi*32768 + lo) % 1000000000
}

func main() {
	var state int64 = 3632
	var check int64
	for q := 0; q < 10; q++ {
		k := drawValue(&state)
		nums := make([]int64, 0, 20000)
		for i := 0; i < 20000; i++ {
			nums = append(nums,
				drawValue(&state))
		}
		check = (check*131 +
			countXorSubarrays(nums, k)%
				1000000007) % 1000000007
	}
	fmt.Printf("10 cases: checksum %d\n", check)
}
