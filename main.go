package main

import (
	"fmt"
	"os"
	"os/signal"
	"syscall"

	"github.com/cometbft/cometbft/abci/server"
	"github.com/cometbft/cometbft/libs/log"
)

func main() {
	app := NewAdaptiveApp()

	logger := log.NewTMLogger(log.NewSyncWriter(os.Stdout))

	// Start the ABCI Server
	srv := server.NewSocketServer("tcp://127.0.0.1:26658", app)
	srv.SetLogger(logger)

	if err := srv.Start(); err != nil {
		fmt.Println(err)
		os.Exit(1)
	}

	fmt.Println("Adaptive BCFL App started on port 26658...")

	// Wait forever until you hit Ctrl+C
	c := make(chan os.Signal, 1)
	signal.Notify(c, os.Interrupt, syscall.SIGTERM)
	<-c
}
