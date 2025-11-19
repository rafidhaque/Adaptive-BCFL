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
	
	// SIMULATE THE LATENCY HERE (For your Experiment)
	if app.CurrentMode == "PESSIMISTIC" {
		// Simulate heavy ZKP math
		time.Sleep(200 * time.Millisecond) 
	}

	// If the transaction data is "switch_to_pessimistic", change mode
	txData := string(req.Tx)
	if txData == "switch_to_pessimistic" {
		app.CurrentMode = "PESSIMISTIC"
		fmt.Println("!!! MODE SWITCHED TO PESSIMISTIC !!!")
	} else if txData == "switch_to_optimistic" {
		app.CurrentMode = "OPTIMISTIC"
		fmt.Println("!!! MODE SWITCHED TO OPTIMISTIC !!!")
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