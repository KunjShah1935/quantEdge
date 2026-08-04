import React from 'react';
import { NavLink } from 'react-router-dom';
import { LayoutDashboard, TrendingUp, Cpu, Database, BarChart3, Briefcase, X } from 'lucide-react';

interface SidebarProps {
  isOpen: boolean;
  onClose: () => void;
}

const navItems = [
  { path: '/', label: 'Dashboard', icon: LayoutDashboard },
  { path: '/stocks', label: 'Watchlist', icon: TrendingUp },
  { path: '/strategies', label: 'Strategies', icon: Cpu },
  { path: '/backtests', label: 'Backtests', icon: Database },
  { path: '/analytics', label: 'Analytics', icon: BarChart3 },
  { path: '/portfolio', label: 'Portfolio', icon: Briefcase },
];

export const Sidebar: React.FC<SidebarProps> = ({ isOpen, onClose }) => {
  return (
    <>
      {/* Mobile Drawer Overlay Backdrop */}
      {isOpen && (
        <div 
          onClick={onClose}
          className="fixed inset-0 z-40 bg-slate-900/40 dark:bg-black/60 md:hidden transition-opacity duration-150"
        />
      )}

      {/* Sidebar container */}
      <aside 
        className={`fixed top-0 bottom-0 left-0 z-50 flex flex-col w-64 bg-white dark:bg-[#121620] border-r border-slate-200 dark:border-[#222836] transform md:transform-none md:static transition-transform duration-150 ease-in-out ${
          isOpen ? 'translate-x-0' : '-translate-x-full md:translate-x-0'
        }`}
      >
        {/* Header / Logo */}
        <div className="flex items-center justify-between h-14 px-5 border-b border-slate-200 dark:border-[#222836]">
          <div className="flex items-center space-x-2">
            <span className="h-6 w-1 bg-indigo-600 dark:bg-indigo-500 rounded-sm"></span>
            <span className="font-sans font-black tracking-tight text-sm text-slate-900 dark:text-white uppercase">
              Quant<span className="text-indigo-600 dark:text-indigo-450 font-medium">Edge</span>
            </span>
          </div>
          <button 
            onClick={onClose}
            className="p-1 text-slate-500 hover:text-slate-900 dark:text-slate-400 dark:hover:text-white md:hidden cursor-pointer"
          >
            <X className="h-4 w-4" />
          </button>
        </div>

        {/* Navigation items */}
        <nav className="flex-1 px-3 py-4 space-y-1 overflow-y-auto">
          {navItems.map((item) => (
            <NavLink
              key={item.path}
              to={item.path}
              onClick={onClose}
              className={({ isActive }) => 
                `flex items-center px-4 py-2.5 text-xs font-semibold rounded duration-150 transition-colors ${
                  isActive 
                    ? 'bg-slate-100 dark:bg-slate-800/80 text-indigo-600 dark:text-indigo-400 border-l-2 border-indigo-600 dark:border-indigo-400' 
                    : 'text-slate-600 dark:text-slate-400 hover:bg-slate-50 dark:hover:bg-slate-800/30 hover:text-slate-900 dark:hover:text-slate-200'
                }`
              }
            >
              <item.icon className="h-4 w-4 mr-3 shrink-0" />
              {item.label}
            </NavLink>
          ))}
        </nav>

        {/* Footer info (Bloomberg-like details) */}
        <div className="p-4 border-t border-slate-200 dark:border-[#222836] text-[10px] font-mono text-slate-400 dark:text-slate-500 space-y-0.5">
          <div>FEED: ACTIVE (0.2ms)</div>
          <div>PLATFORM: v1.0.0 (BETA)</div>
        </div>
      </aside>
    </>
  );
};
