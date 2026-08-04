import React from 'react';
import { Menu, Sun, Moon, Bell, Wifi, Search, User } from 'lucide-react';
import { useTheme } from '../context/ThemeContext';

interface NavbarProps {
  onMenuToggle: () => void;
}

export const Navbar: React.FC<NavbarProps> = ({ onMenuToggle }) => {
  const { theme, toggleTheme } = useTheme();

  return (
    <header className="sticky top-0 z-30 flex items-center justify-between h-14 px-4 bg-white dark:bg-[#121620] border-b border-slate-200 dark:border-[#222836] transition-colors duration-150">
      {/* Left side: Hamburger + Search */}
      <div className="flex items-center space-x-3 flex-1">
        <button 
          onClick={onMenuToggle}
          className="p-1.5 text-slate-500 hover:text-slate-900 dark:text-slate-400 dark:hover:text-slate-100 rounded md:hidden cursor-pointer"
        >
          <Menu className="h-5 w-5" />
        </button>

        {/* Global search mock */}
        <div className="relative max-w-xs w-full hidden sm:block">
          <span className="absolute inset-y-0 left-0 pl-2.5 flex items-center text-slate-400">
            <Search className="h-3.5 w-3.5" />
          </span>
          <input 
            type="text" 
            placeholder="Search orders, tickers, bots..."
            className="w-full pl-8 pr-3 py-1 text-[11px] bg-slate-50 dark:bg-[#0c0f16] border border-slate-200 dark:border-[#222836] text-slate-900 dark:text-slate-100 rounded focus:outline-hidden focus:border-indigo-500 font-sans"
          />
        </div>
      </div>

      {/* Right side: Health indicator, Theme switcher, Notifications, Profile */}
      <div className="flex items-center space-x-3.5">
        {/* Connection state */}
        <div className="flex items-center space-x-1.5 text-[10px] font-mono font-bold text-slate-500 dark:text-slate-400 bg-slate-50 dark:bg-[#0c0f16] border border-slate-200 dark:border-[#222836] px-2 py-0.5 rounded">
          <Wifi className="h-3.5 w-3.5 text-emerald-500" />
          <span className="hidden md:inline">GATEWAY COMPILER</span>
        </div>

        {/* Theme Toggle */}
        <button 
          onClick={toggleTheme}
          className="p-1.5 text-slate-500 hover:text-slate-950 dark:text-slate-400 dark:hover:text-slate-100 rounded hover:bg-slate-50 dark:hover:bg-slate-800/40 transition cursor-pointer"
          title={theme === 'dark' ? 'Switch to light mode' : 'Switch to dark mode'}
        >
          {theme === 'dark' ? <Sun className="h-4 w-4" /> : <Moon className="h-4 w-4" />}
        </button>

        {/* Notifications */}
        <button 
          className="relative p-1.5 text-slate-500 hover:text-slate-950 dark:text-slate-400 dark:hover:text-slate-100 rounded hover:bg-slate-50 dark:hover:bg-slate-800/40 transition cursor-pointer"
        >
          <Bell className="h-4 w-4" />
          <span className="absolute top-1 right-1 h-1.5 w-1.5 bg-rose-500 rounded-full"></span>
        </button>

        {/* User profile dropdown mock */}
        <div className="flex items-center space-x-2 border-l border-slate-200 dark:border-slate-850 pl-3.5">
          <div className="flex items-center justify-center h-7 w-7 rounded-full bg-indigo-50 dark:bg-indigo-950/40 text-indigo-600 dark:text-indigo-400 border border-indigo-200 dark:border-indigo-800">
            <User className="h-4 w-4" />
          </div>
          <div className="text-left hidden lg:block leading-none">
            <div className="text-[11px] font-semibold text-slate-900 dark:text-slate-100">QUANTE-0209</div>
            <div className="text-[9px] text-slate-400 dark:text-slate-500 font-mono mt-0.5">INSTITUTIONAL</div>
          </div>
        </div>
      </div>
    </header>
  );
};
