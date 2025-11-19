package main

import (
	"fmt"
	"time"
	abcitypes "github.com/cometbft/cometbft/abci/types"
)

// 1. Define the Application
type AdaptiveApp struct {
	abcitypes.BaseApplication // Inherit empty methods
	CurrentMode string        // "OPTIMISTIC" or "PESSIMISTIC"
}

// 2. Create a new instance
func NewAdaptiveApp() *AdaptiveApp {
	return &AdaptiveApp{
		CurrentMode: "OPTIMISTIC",
	}
}

// 3. This runs for every transaction!
func (app *AdaptiveApp) DeliverTx(req abcitypes.RequestDeliverTx) abcitypes.ResponseDeliverTx {
	
	txData := string(req.Tx)

	// SIMULATE THE LATENCY
	if app.CurrentMode == "PESSIMISTIC" {
		// Print a dot to show we are struggling
		fmt.Print(".") 
		// Sleep 300ms per transaction. 
        // If we get 20 txs in a block, that is 6 seconds of lag!
        time.Sleep(300 * time.Millisecond) 
	}

	// Check for mode switch commands
	if txData == "switch_to_pessimistic" {
		app.CurrentMode = "PESSIMISTIC"
		fmt.Println("\n!!! MODE SWITCHED TO PESSIMISTIC (ZKP ENABLED) !!!")
	} else if txData == "switch_to_optimistic" {
		app.CurrentMode = "OPTIMISTIC"
		fmt.Println("\n!!! MODE SWITCHED TO OPTIMISTIC (FAST) !!!")
	}

	return abcitypes.ResponseDeliverTx{Code: 0}
}

// 4. Required boilerplate
func (app *AdaptiveApp) Info(req abcitypes.RequestInfo) abcitypes.ResponseInfo {
	return abcitypes.ResponseInfo{}
}
func (app *AdaptiveApp) CheckTx(req abcitypes.RequestCheckTx) abcitypes.ResponseCheckTx {
	return abcitypes.ResponseCheckTx{Code: 0}
}
func (app *AdaptiveApp) Commit() abcitypes.ResponseCommit {
	return abcitypes.ResponseCommit{}
}
func (app *AdaptiveApp) Query(req abcitypes.RequestQuery) abcitypes.ResponseQuery {
	return abcitypes.ResponseQuery{}
}
func (app *AdaptiveApp) InitChain(req abcitypes.RequestInitChain) abcitypes.ResponseInitChain {
	return abcitypes.ResponseInitChain{}
}
func (app *AdaptiveApp) BeginBlock(req abcitypes.RequestBeginBlock) abcitypes.ResponseBeginBlock {
	return abcitypes.ResponseBeginBlock{}
}
func (app *AdaptiveApp) EndBlock(req abcitypes.RequestEndBlock) abcitypes.ResponseEndBlock {
	return abcitypes.ResponseEndBlock{}
}
func (app *AdaptiveApp) ListSnapshots(req abcitypes.RequestListSnapshots) abcitypes.ResponseListSnapshots {
	return abcitypes.ResponseListSnapshots{}
}
func (app *AdaptiveApp) OfferSnapshot(req abcitypes.RequestOfferSnapshot) abcitypes.ResponseOfferSnapshot {
	return abcitypes.ResponseOfferSnapshot{}
}
func (app *AdaptiveApp) LoadSnapshotChunk(req abcitypes.RequestLoadSnapshotChunk) abcitypes.ResponseLoadSnapshotChunk {
	return abcitypes.ResponseLoadSnapshotChunk{}
}
func (app *AdaptiveApp) ApplySnapshotChunk(req abcitypes.RequestApplySnapshotChunk) abcitypes.ResponseApplySnapshotChunk {
	return abcitypes.ResponseApplySnapshotChunk{}
}