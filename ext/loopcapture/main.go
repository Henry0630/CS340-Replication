// Loop-capture extension workload.
//
// The paper (Section 6.1) attributes 11 of its non-blocking bugs to anonymous
// functions that capture a loop variable shared across iterations. This program
// reproduces the *mechanism* the paper blames, in the smallest form that keeps
// it deterministic: workers are registered inside a loop and released by a
// barrier, so nothing depends on the scheduler.
//
// The two arms of the experiment run this identical file on the identical
// toolchain. Only the module's `go` directive differs, which is what selects
// the per-iteration loop-variable semantics introduced in Go 1.22.
package main

import (
	"fmt"
	"os"
	"runtime"
	"sort"
	"strconv"
	"strings"
	"sync"
)

const workers = 8

func main() {
	start := make(chan struct{})
	var wg sync.WaitGroup
	var mu sync.Mutex
	observed := make([]int, 0, workers)

	for i := 0; i < workers; i++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			<-start
			mu.Lock()
			observed = append(observed, i)
			mu.Unlock()
		}()
	}
	close(start)
	wg.Wait()

	sort.Ints(observed)
	distinct := 0
	for idx, v := range observed {
		if idx == 0 || v != observed[idx-1] {
			distinct++
		}
	}

	verdict := "per-iteration"
	switch {
	case distinct == 1:
		verdict = "captured"
	case distinct != workers:
		verdict = "mixed"
	}

	vals := make([]string, len(observed))
	for i, v := range observed {
		vals[i] = strconv.Itoa(v)
	}

	fmt.Printf("arm=%s run=%s runtime=%s distinct=%d values=%s verdict=%s\n",
		os.Getenv("EXT_ARM"), os.Getenv("EXT_RUN"), runtime.Version(),
		distinct, strings.Join(vals, ","), verdict)
}
