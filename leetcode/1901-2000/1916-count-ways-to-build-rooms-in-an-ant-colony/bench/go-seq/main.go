// LeetCode #1916: Count Ways to Build Rooms in an Ant Colony --
// the bench in Go: the ★ arm over 200 calls, as ways_to_build_rooms.kara.
package main

import "fmt"

const mod = 1000000007

func power(base, exp int64) int64 {
	result, b, e := int64(1), base%mod, exp
	for e > 0 {
		if e%2 == 1 {
			result = result * b % mod
		}
		b = b * b % mod
		e /= 2
	}
	return result
}

func waysToBuildRooms(prevRoom []int64) int64 {
	n := len(prevRoom)
	size := make([]int64, n)
	for v := range size {
		size[v] = 1
	}
	children := make([][]int, n)
	for v := 1; v < n; v++ {
		children[prevRoom[v]] = append(children[prevRoom[v]], v)
	}
	order := []int{0}
	for at := 0; at < len(order); at++ {
		order = append(order, children[order[at]]...)
	}
	for k := len(order) - 1; k >= 0; k-- {
		if v := order[k]; v != 0 {
			size[prevRoom[v]] += size[v]
		}
	}
	product, factorial := int64(1), int64(1)
	for v := 0; v < n; v++ {
		product = product * size[v] % mod
		factorial = factorial * int64(v+1) % mod
	}
	return factorial * power(product, mod-2) % mod
}

var seed int64 = 1916

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func treeOf(n int) []int64 {
	order := make([]int64, n)
	for i := range order {
		order[i] = int64(i)
	}
	for i := n - 1; i >= 2; i-- {
		j := 1 + nextRandom()%int64(i)
		order[i], order[j] = order[j], order[i]
	}
	prev := make([]int64, n)
	prev[0] = -1
	for i := 1; i < n; i++ {
		prev[order[i]] = order[nextRandom()%int64(i)]
	}
	return prev
}

func main() {
	trees := make([][]int64, 20)
	for t := range trees {
		trees[t] = treeOf(100000)
	}
	var check int64
	for i := int64(0); i < 200; i++ {
		ways := waysToBuildRooms(trees[(check+i)%20])
		check = (check*31 + ways) % 1000000007
	}
	fmt.Printf("200 calls: checksum %d\n", check)
}
