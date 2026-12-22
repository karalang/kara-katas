// LeetCode #1826 bench -- Go: the star arm (first difference, both
// hypotheses) on 200 rounds of 100000 values from 0 to 100, drawn
// from the LCG, the dropped value at position 99990 and the faulty
// sensor alternating each round.
package main

import "fmt"

func badSensor(sensor1, sensor2 []int32) int32 {
	n := len(sensor1)
	i := 0
	for i < n && sensor1[i] == sensor2[i] {
		i++
	}
	if i == n {
		return -1
	}
	hyp1, hyp2 := true, true
	for k := i; k < n-1; k++ {
		if sensor1[k] != sensor2[k+1] {
			hyp1 = false
			break
		}
	}
	for k := i; k < n-1; k++ {
		if sensor2[k] != sensor1[k+1] {
			hyp2 = false
			break
		}
	}
	if hyp1 && !hyp2 {
		return 1
	}
	if hyp2 && !hyp1 {
		return 2
	}
	return -1
}

func main() {
	var seed int64 = 1826
	var check int64
	for round := 0; round < 200; round++ {
		truth := make([]int32, 100001)
		for i := range truth {
			seed = (seed*1103515245 + 12345) % 2147483648
			truth[i] = int32((seed / 65536) % 101)
		}
		faultyArr := make([]int32, 100000)
		for k := range faultyArr {
			if k < 99990 {
				faultyArr[k] = truth[k]
			} else {
				faultyArr[k] = truth[k+1]
			}
		}
		other := truth[:100000]
		var s1, s2 []int32
		if round%2 == 0 {
			s1, s2 = faultyArr, other
		} else {
			s1, s2 = other, faultyArr
		}
		check = (check*131 + int64(badSensor(s1, s2)) + 2) % 1000000007
	}
	fmt.Printf("200 rounds of 100000 numbers: checksum %d\n", check)
}
