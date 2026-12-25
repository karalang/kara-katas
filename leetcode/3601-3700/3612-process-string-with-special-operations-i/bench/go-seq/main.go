// Bench for LeetCode #3612: the
// star arm on 1000 strings
// generated in the loop from the
// LCG seeded 3612 -- state = (state
// * 1103515245 + 12345) %
// 2147483648, draw = state / 65536
// -- continuing across cases. Each
// string is 4 + draw % 3 lowercase
// letters (each letter a draw
// modulo 26), then fourteen '#'
// operations with a '%' interleaved
// after the fifth and tenth '#',
// for a length of 20..22. The
// fourteen doublings grow the 4..6
// starting letters to a result of
// 65536..98304 characters, and the
// two reversals exercise the star
// arm's lazy flag at large sizes:
// '#' materializes the logical
// order and duplicates it, '%'
// itself is O(1). Generation is
// inside the timed region for every
// implementation. The sink folds
// each result's length and the
// character codes at positions 0,
// len/4, len/2, 3*len/4 and len-1,
// each as check = (check * 131 +
// value) % 1000000007, and prints
// "1000 cases: checksum N".

package main

import "fmt"

// A circular-buffer deque of bytes:
// buf[head .. head+len) modulo
// len(buf) is the physical order.
type deque struct {
	buf  []byte
	head int64
	len  int64
}

func (d *deque) grow() {
	ncap := int64(16)
	if len(d.buf) > 0 {
		ncap = int64(len(d.buf)) * 2
	}
	nbuf := make([]byte, ncap)
	for i := int64(0); i < d.len; i++ {
		nbuf[i] = d.buf[(d.head+i)%
			int64(len(d.buf))]
	}
	d.buf = nbuf
	d.head = 0
}

func (d *deque) pushBack(c byte) {
	if d.len == int64(len(d.buf)) {
		d.grow()
	}
	d.buf[(d.head+d.len)%
		int64(len(d.buf))] = c
	d.len++
}

func (d *deque) pushFront(c byte) {
	if d.len == int64(len(d.buf)) {
		d.grow()
	}
	capacity := int64(len(d.buf))
	d.head = (d.head - 1 + capacity) %
		capacity
	d.buf[d.head] = c
	d.len++
}

func (d *deque) popBack() {
	if d.len > 0 {
		d.len--
	}
}

func (d *deque) popFront() {
	if d.len > 0 {
		d.head = (d.head + 1) %
			int64(len(d.buf))
		d.len--
	}
}

// duplicate materializes for '#':
// rebuild in logical order (reversed
// while the flag is set) duplicated,
// head at 0; the caller clears the
// flag.
func (d *deque) duplicate(rev bool) {
	n := d.len
	ncap := int64(16)
	if n > 0 {
		ncap = 2 * n
	}
	nbuf := make([]byte, ncap)
	for i := int64(0); i < n; i++ {
		idx := i
		if rev {
			idx = n - 1 - i
		}
		nbuf[i] = d.buf[(d.head+idx)%
			int64(len(d.buf))]
	}
	copy(nbuf[n:], nbuf[:n])
	d.buf = nbuf
	d.head = 0
	d.len = 2 * n
}

func processStr(s string) string {
	d := &deque{}
	rev := false
	for i := 0; i < len(s); i++ {
		c := s[i]
		switch {
		case c == '*':
			if rev {
				d.popFront()
			} else {
				d.popBack()
			}
		case c == '#':
			d.duplicate(rev)
			rev = false
		case c == '%':
			rev = !rev
		case rev:
			d.pushFront(c)
		default:
			d.pushBack(c)
		}
	}
	out := make([]byte, d.len)
	for i := int64(0); i < d.len; i++ {
		idx := i
		if rev {
			idx = d.len - 1 - i
		}
		out[i] = d.buf[(d.head+idx)%
			int64(len(d.buf))]
	}
	return string(out)
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func fold(check, val int64) int64 {
	return (check*131 + val) % 1000000007
}

func main() {
	var state int64 = 3612
	var check int64
	for t := 0; t < 1000; t++ {
		letters := 4 +
			nextRandom(&state)%3
		cs := make([]byte, 0, 24)
		for i := int64(0); i < letters; i++ {
			cs = append(cs, byte('a'+
				nextRandom(&state)%26))
		}
		for k := int64(1); k < 15; k++ {
			cs = append(cs, '#')
			if k == 5 || k == 10 {
				cs = append(cs, '%')
			}
		}
		ans := processStr(string(cs))
		n := int64(len(ans))
		check = fold(check, n)
		positions := []int64{0, n / 4,
			n / 2, 3 * n / 4, n - 1}
		for _, pos := range positions {
			check = fold(check,
				int64(ans[pos]))
		}
	}
	fmt.Printf("1000 cases: checksum %d\n",
		check)
}
