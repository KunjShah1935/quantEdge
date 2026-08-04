import React, { useState } from 'react';
import { Search, ArrowUpRight, ArrowDownRight, RefreshCw, SlidersHorizontal } from 'lucide-react';

const initialStocks = [
  { ticker: 'SPY', name: 'SPDR S&P 500 ETF', price: 512.20, change: 4.80, changePct: 0.95, volume: '62.4M', bid: 512.18, ask: 512.22, high: 513.00, low: 508.50 },
  { ticker: 'QQQ', name: 'Invesco QQQ Trust', price: 438.45, change: 6.12, changePct: 1.41, volume: '41.1M', bid: 438.40, ask: 438.50, high: 439.10, low: 432.20 },
  { ticker: 'AAPL', name: 'Apple Inc.', price: 174.50, change: -1.25, changePct: -0.71, volume: '52.3M', bid: 174.48, ask: 174.51, high: 176.00, low: 173.50 },
  { ticker: 'MSFT', name: 'Microsoft Corporation', price: 420.15, change: 3.42, changePct: 0.82, volume: '22.8M', bid: 420.10, ask: 420.20, high: 422.90, low: 416.30 },
  { ticker: 'NVDA', name: 'NVIDIA Corporation', price: 875.20, change: 24.15, changePct: 2.84, volume: '38.9M', bid: 875.10, ask: 875.30, high: 880.00, low: 852.00 },
  { ticker: 'TSLA', name: 'Tesla Inc.', price: 171.05, change: -4.30, changePct: -2.45, volume: '88.2M', bid: 171.01, ask: 171.08, high: 178.50, low: 170.01 },
  { ticker: 'AMD', name: 'Advanced Micro Devices', price: 168.20, change: 5.12, changePct: 3.14, volume: '64.5M', bid: 168.18, ask: 168.23, high: 170.00, low: 162.10 },
  { ticker: 'AMZN', name: 'Amazon.com Inc.', price: 180.10, change: -0.90, changePct: -0.50, volume: '31.2M', bid: 180.05, ask: 180.12, high: 182.40, low: 179.30 },
];

export const Stocks: React.FC = () => {
  const [stocks, setStocks] = useState(initialStocks);
  const [search, setSearch] = useState('');
  const [filterType, setFilterType] = useState<'all' | 'gainers' | 'losers'>('all');

  const filteredStocks = stocks.filter((stock) => {
    const matchesSearch = stock.ticker.toLowerCase().includes(search.toLowerCase()) || 
                          stock.name.toLowerCase().includes(search.toLowerCase());
    if (!matchesSearch) return false;
    
    if (filterType === 'gainers') return stock.change > 0;
    if (filterType === 'losers') return stock.change < 0;
    return true;
  });

  const handleRefresh = () => {
    // Simulated price tick fluctuations for standard institutional feel
    setStocks(prev => prev.map(stock => {
      const scale = stock.price * 0.002;
      const tick = (Math.random() - 0.5) * scale;
      const newPrice = stock.price + tick;
      const newChange = stock.change + tick;
      return {
        ...stock,
        price: Number(newPrice.toFixed(2)),
        change: Number(newChange.toFixed(2)),
        changePct: Number(((newChange / (newPrice - newChange)) * 100).toFixed(2)),
        bid: Number((newPrice - 0.02).toFixed(2)),
        ask: Number((newPrice + 0.02).toFixed(2)),
      };
    }));
  };

  return (
    <div className="space-y-6">
      {/* Page Header */}
      <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4">
        <div>
          <h2 className="text-xl font-bold text-slate-900 dark:text-slate-50">Market Watchlist</h2>
          <p className="text-xs text-slate-500 dark:text-slate-400">Real-time quotes, bids, asks, and trading volumes</p>
        </div>
        <button 
          onClick={handleRefresh}
          className="flex items-center px-3 py-1.5 bg-slate-100 dark:bg-slate-800 text-slate-700 dark:text-slate-300 hover:bg-slate-200 dark:hover:bg-slate-700 font-semibold rounded text-xs border border-slate-200 dark:border-slate-700 cursor-pointer transition duration-150"
        >
          <RefreshCw className="h-3.5 w-3.5 mr-1.5" /> Trigger Ticks
        </button>
      </div>

      {/* Filters Bar */}
      <div className="bg-white dark:bg-[#121620] border border-slate-200 dark:border-[#222836] p-4 rounded flex flex-col md:flex-row md:items-center gap-4">
        {/* Search */}
        <div className="relative flex-1">
          <span className="absolute inset-y-0 left-0 pl-3 flex items-center text-slate-400">
            <Search className="h-4 w-4" />
          </span>
          <input 
            type="text" 
            placeholder="Search by symbol or name..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            className="w-full pl-9 pr-4 py-1.5 text-xs bg-slate-50 dark:bg-[#0c0f16] border border-slate-200 dark:border-[#222836] text-slate-900 dark:text-slate-100 focus:outline-hidden focus:border-indigo-500 rounded font-sans"
          />
        </div>

        {/* Action Filters */}
        <div className="flex flex-wrap items-center gap-2 text-xs">
          <span className="text-slate-500 dark:text-slate-400 flex items-center mr-1">
            <SlidersHorizontal className="h-3.5 w-3.5 mr-1" /> Filters:
          </span>
          <button 
            onClick={() => setFilterType('all')}
            className={`px-3 py-1.5 rounded cursor-pointer border transition font-semibold ${
              filterType === 'all' 
                ? 'bg-slate-100 dark:bg-slate-800 border-slate-300 dark:border-slate-700 text-slate-900 dark:text-slate-100' 
                : 'border-transparent text-slate-500 dark:text-slate-400 hover:text-slate-950 dark:hover:text-slate-100'
            }`}
          >
            All Securities
          </button>
          <button 
            onClick={() => setFilterType('gainers')}
            className={`px-3 py-1.5 rounded cursor-pointer border transition font-semibold ${
              filterType === 'gainers' 
                ? 'bg-emerald-50 dark:bg-emerald-950/20 border-emerald-300 dark:border-emerald-900/40 text-emerald-700 dark:text-emerald-400' 
                : 'border-transparent text-slate-500 dark:text-slate-400 hover:text-slate-950 dark:hover:text-slate-100'
            }`}
          >
            Gainers
          </button>
          <button 
            onClick={() => setFilterType('losers')}
            className={`px-3 py-1.5 rounded cursor-pointer border transition font-semibold ${
              filterType === 'losers' 
                ? 'bg-rose-50 dark:bg-rose-950/20 border-rose-300 dark:border-rose-900/40 text-rose-700 dark:text-rose-400' 
                : 'border-transparent text-slate-500 dark:text-slate-400 hover:text-slate-950 dark:hover:text-slate-100'
            }`}
          >
            Losers
          </button>
        </div>
      </div>

      {/* Main Securities Watchlist */}
      <div className="bg-white dark:bg-[#121620] border border-slate-200 dark:border-[#222836] rounded overflow-hidden">
        <div className="overflow-x-auto">
          <table className="w-full text-left border-collapse text-xs">
            <thead>
              <tr className="border-b border-slate-200 dark:border-[#222836] text-slate-500 dark:text-slate-400 uppercase tracking-wider font-semibold">
                <th className="py-3 px-4">Symbol</th>
                <th className="py-3 px-4">Company Name</th>
                <th className="py-3 px-4 text-right">Price</th>
                <th className="py-3 px-4 text-right">Change</th>
                <th className="py-3 px-4 text-right">Change %</th>
                <th className="py-3 px-4 text-right">Bid</th>
                <th className="py-3 px-4 text-right">Ask</th>
                <th className="py-3 px-4 text-right">Daily High</th>
                <th className="py-3 px-4 text-right">Daily Low</th>
                <th className="py-3 px-4 text-right">Volume</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100 dark:divide-slate-800/50 font-mono text-slate-800 dark:text-slate-300">
              {filteredStocks.length > 0 ? (
                filteredStocks.map((stock) => {
                  const isPositive = stock.change >= 0;
                  return (
                    <tr key={stock.ticker} className="hover:bg-slate-50 dark:hover:bg-slate-850/40 transition">
                      <td className="py-3.5 px-4 font-bold text-slate-900 dark:text-slate-50">{stock.ticker}</td>
                      <td className="py-3.5 px-4 font-sans text-slate-500 dark:text-slate-400">{stock.name}</td>
                      <td className="py-3.5 px-4 text-right font-bold text-slate-900 dark:text-slate-100">${stock.price.toFixed(2)}</td>
                      <td className={`py-3.5 px-4 text-right font-bold ${isPositive ? 'text-emerald-600 dark:text-emerald-400' : 'text-rose-600 dark:text-rose-400'}`}>
                        {isPositive ? '+' : ''}{stock.change.toFixed(2)}
                      </td>
                      <td className={`py-3.5 px-4 text-right font-semibold ${isPositive ? 'text-emerald-600 dark:text-emerald-400' : 'text-rose-600 dark:text-rose-400'}`}>
                        <span className="inline-flex items-center">
                          {isPositive ? <ArrowUpRight className="h-3 w-3 mr-0.5" /> : <ArrowDownRight className="h-3 w-3 mr-0.5" />}
                          {stock.changePct.toFixed(2)}%
                        </span>
                      </td>
                      <td className="py-3.5 px-4 text-right text-slate-600 dark:text-slate-400">${stock.bid.toFixed(2)}</td>
                      <td className="py-3.5 px-4 text-right text-slate-600 dark:text-slate-400">${stock.ask.toFixed(2)}</td>
                      <td className="py-3.5 px-4 text-right text-slate-700 dark:text-slate-300">${stock.high.toFixed(2)}</td>
                      <td className="py-3.5 px-4 text-right text-slate-700 dark:text-slate-300">${stock.low.toFixed(2)}</td>
                      <td className="py-3.5 px-4 text-right text-slate-500 dark:text-slate-450">{stock.volume}</td>
                    </tr>
                  );
                })
              ) : (
                <tr>
                  <td colSpan={10} className="py-8 text-center text-slate-500 dark:text-slate-400 font-sans">
                    No securities matching search parameters.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};
