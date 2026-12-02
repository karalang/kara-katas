package main

import "fmt"

func splitPainting(segments [][3]int64) [][3]int64 {
	top := int64(0)
	for _, s := range segments {
		top = max(top, s[1])
	}
	delta := make([]int64, top+1)
	cut := make([]bool, top+1)
	for _, s := range segments {
		delta[s[0]] += s[2]
		delta[s[1]] -= s[2]
		cut[s[0]] = true
		cut[s[1]] = true
	}
	painting := make([][3]int64, 0)
	sum := int64(0)
	from := int64(0)
	for x := int64(0); x <= top; x++ {
		if !cut[x] {
			continue
		}
		if sum > 0 {
			painting = append(painting, [3]int64{from, x, sum})
		}
		sum += delta[x]
		from = x
	}
	return painting
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func two(seed *int64) int64 {
	a := nextRandom(seed)
	b := nextRandom(seed)
	return a*32768 + b
}

func main() {
	seed := int64(1943)
	paintings := make([][][3]int64, 0, 10)
	for p := 0; p < 10; p++ {
		segments := make([][3]int64, 0, 20000)
		for i := int64(0); i < 20000; i++ {
			start := 1 + two(&seed)%95000
			end := start + 1 + two(&seed)%5000
			color := i*50000 + 1 + two(&seed)%50000
			segments = append(segments, [3]int64{start, end, color})
		}
		paintings = append(paintings, segments)
	}
	check := int64(0)
	for c := 0; c < 200; c++ {
		for _, p := range splitPainting(paintings[check%10]) {
			check = (check*31 + p[0] + p[1] + p[2]) % 1000000007
		}
	}
	fmt.Printf("200 calls: checksum %d\n", check)
}
