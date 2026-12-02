// LeetCode #2591: Distribute Money to Maximum Children -- the ★ arm in
// Go, benched: the same closed form and the same workload as money.kara.
package main

import "fmt"

func distMoney(money, children int64) int64 {
	if money < children {
		return -1
	}
	rest := money - children
	eights := min(rest/7, children)
	left := rest - 7*eights
	if eights == children && left > 0 {
		return eights - 1
	}
	if eights == children-1 && left == 3 {
		return eights - 1
	}
	return eights
}

func main() {
	var check int64
	for sweep := int64(0); sweep < 10000; sweep++ {
		for money := int64(1); money <= 200; money++ {
			for children := int64(2); children <= 30; children++ {
				check = (check*31 + distMoney(money, children) + 1 + sweep) % 1000000007
			}
		}
	}
	fmt.Printf("10000 sweeps over 5800 cases: checksum %d\n", check)
}
