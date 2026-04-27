import React from "react";
import "./App.css";

function BitcoinTerminal({ data, onClose }) {
  if (!data) return null;

  const getSignal = () => {
    if (!data.predicted_price || !data.live_price) return "NEUTRAL";

    if (data.predicted_price > data.live_price) return "STRONG BUY";
    if (data.predicted_price < data.live_price) return "STRONG SELL";
    return "NEUTRAL";
  };

  const signal = getSignal();

  return (
    <div className="terminal-overlay" onClick={onClose}>
      <div
        className="terminal-card"
        onClick={(e) => e.stopPropagation()}
      >
        {/* HEADER */}
        <div className="terminal-header">
          <div className="btc-title">
            <img
              src="https://cryptologos.cc/logos/bitcoin-btc-logo.png"
              alt="btc"
              className="btc-logo"
            />
            <h2>BITCOIN TERMINAL</h2>
          </div>

          <span className="close-btn" onClick={onClose}>
            ×
          </span>
        </div>

        <p className="status">● NEURAL DATA ACTIVE</p>

        {/* PRICE BOXES */}
        <div className="terminal-grid">
          <div className="box">
            <p>MARKET PRICE</p>
            <h3>
              USD {Number(data.live_price).toLocaleString()}
            </h3>
          </div>

          <div className="box">
            <p>AI TARGET</p>
            <h3>
              USD {Number(data.predicted_price).toFixed(2)}
            </h3>
          </div>
        </div>

        {/* SIGNAL + SENTIMENT */}
        <div className="terminal-grid">
          <div className={`box signal ${signal.toLowerCase().replace(" ", "-")}`}>
            <p>SIGNAL</p>
            <h3>{signal}</h3>
          </div>

          <div className="box">
            <p>SENTIMENT</p>
            <h3>{data.sentiment || "NEUTRAL"} ⚖️</h3>
          </div>
        </div>

        {/* FEED */}
        <div className="feed">
          🤖 {data.bot_message || "Analyzing market conditions..."}
        </div>
      </div>
    </div>
  );
}

export default BitcoinTerminal;