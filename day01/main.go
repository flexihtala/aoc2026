package main

import (
	"cmp"
	"fmt"
	"os"
	"slices"
	"strings"
	"strconv"
)

const InputFileName = "input.txt"

func readInput() []int {
	data, _ := os.ReadFile(InputFileName)
	strData := string(data)
	strData = strings.TrimSpace(strData)
	slice := strings.Split(strData, "\n")
	result := make([]int, 0, len(slice))
	for _, number := range slice {
		number, _ := strconv.Atoi(number)
		result = append(result, number)
	}

	return result
}

func getSortedNumbers() []int {
	data := readInput()
	
	freqDict := make(map[int]int)

	for _, number := range data {
		freqDict[number] += 1
	}

	keys := make([]int, 0, len(freqDict))
	for key := range freqDict {
		keys = append(keys, key)
	}

	slices.SortFunc(keys, func(a, b int) int {
		return cmp.Compare(freqDict[b], freqDict[a])
	})

	return keys
}

func printFirstAnswer() {
	keys := getSortedNumbers()
	fmt.Println(keys[0] * keys[1] * keys[2])
}

func printSecondAnswer() {
	keys := getSortedNumbers()
	fmt.Println(keys[len(keys)-1] * keys[len(keys)-2] * keys[len(keys)-3])
}

func main() {
	printFirstAnswer()
	printSecondAnswer()
}

