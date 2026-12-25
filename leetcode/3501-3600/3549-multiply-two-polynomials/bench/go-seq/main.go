// LeetCode #3549 bench -- Go: the star
// arm (iterative FFT convolution) on 100
// polynomial pairs generated in the loop
// from the LCG (seed 3549). Each pair has
// two length-1024 polynomials with
// coefficients in -5..=5 (poly1 drawn
// first, then poly2), so the transform
// size is 2048 and every answer
// coefficient is at most 1024 * 25 =
// 25600 in magnitude, well inside exact
// float64 FFT rounding. Generation is
// inside the timed region. The checksum
// folds every answer coefficient in
// order as check = (check * 131 + got +
// 1000000) % 1000000007.

package main

import (
	"fmt"
	"math"
)

func fft(re []float64, im []float64,
	invert bool) {
	n := len(re)
	// Bit-reversal permutation.
	j := 0
	for i := 1; i < n; i++ {
		bit := n / 2
		for (j & bit) != 0 {
			j ^= bit
			bit /= 2
		}
		j ^= bit
		if i < j {
			re[i], re[j] = re[j], re[i]
			im[i], im[j] = im[j], im[i]
		}
	}
	// Butterfly stages.
	for length := 2; length <= n; length *= 2 {
		ang := 2.0 * math.Pi / float64(length)
		if !invert {
			ang = -ang
		}
		wlenRe := math.Cos(ang)
		wlenIm := math.Sin(ang)
		for i := 0; i < n; i += length {
			wRe, wIm := 1.0, 0.0
			for k := 0; k < length/2; k++ {
				uRe, uIm := re[i+k], im[i+k]
				vRe := re[i+k+length/2]*wRe -
					im[i+k+length/2]*wIm
				vIm := re[i+k+length/2]*wIm +
					im[i+k+length/2]*wRe
				re[i+k] = uRe + vRe
				im[i+k] = uIm + vIm
				re[i+k+length/2] = uRe - vRe
				im[i+k+length/2] = uIm - vIm
				wRe, wIm = wRe*wlenRe-wIm*wlenIm,
					wRe*wlenIm+wIm*wlenRe
			}
		}
	}
	if invert {
		for i := 0; i < n; i++ {
			re[i] /= float64(n)
			im[i] /= float64(n)
		}
	}
}

func multiply(poly1 []int64,
	poly2 []int64) []int64 {
	if len(poly1) == 0 || len(poly2) == 0 {
		return nil
	}
	need := len(poly1) + len(poly2) - 1
	size := 1
	for size < need {
		size *= 2
	}
	faRe := make([]float64, size)
	faIm := make([]float64, size)
	for i, c := range poly1 {
		faRe[i] = float64(c)
	}
	fbRe := make([]float64, size)
	fbIm := make([]float64, size)
	for i, c := range poly2 {
		fbRe[i] = float64(c)
	}
	fft(faRe, faIm, false)
	fft(fbRe, fbIm, false)
	for i := 0; i < size; i++ {
		prodRe := faRe[i]*fbRe[i] -
			faIm[i]*fbIm[i]
		faIm[i] = faRe[i]*fbIm[i] +
			faIm[i]*fbRe[i]
		faRe[i] = prodRe
	}
	fft(faRe, faIm, true)
	ans := make([]int64, need)
	for i := 0; i < need; i++ {
		ans[i] = int64(math.Round(faRe[i]))
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) %
		2147483648
	return *seed / 65536
}

func randomPoly(seed *int64, n int) []int64 {
	poly := make([]int64, 0, n)
	for i := 0; i < n; i++ {
		poly = append(poly,
			nextRandom(seed)%11-5)
	}
	return poly
}

func main() {
	var seed int64 = 3549
	var check int64
	for c := 0; c < 100; c++ {
		poly1 := randomPoly(&seed, 1024)
		poly2 := randomPoly(&seed, 1024)
		for _, coef := range multiply(poly1,
			poly2) {
			check = (check*131 + coef +
				1000000) % 1000000007
		}
	}
	fmt.Printf("100 cases: checksum %d\n",
		check)
}
