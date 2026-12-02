// LeetCode #2600: K Items With the Maximum Sum -- the ★ arm in Go,
// benched: the same closed form and the same workload as items.kara.
package main

import "fmt"

func kItemsWithMaximumSum(ones, zeros, negs, k int64) int64 {
	return min(k, ones) - max(k-ones-zeros, 0)
}

func main() {
	var check int64
	for sweep := int64(0); sweep < 600; sweep++ {
		for ones := int64(0); ones <= 50; ones++ {
			for zeros := int64(0); zeros <= 50; zeros++ {
				for negs := int64(0); negs <= 50; negs++ {
					k := (ones*7 + zeros*3 + negs + sweep) % (ones + zeros + negs + 1)
					check = (check*31 + kItemsWithMaximumSum(ones, zeros, negs, k) + 100 + sweep) % 1000000007
				}
			}
		}
	}
	fmt.Printf("600 sweeps over 132651 bags: checksum %d\n", check)
}
