import { Home, MicSignal, Settings, Library } from 'lucide-react';
import type { NavigationSidebarLinks } from '../../components/layout/NavigationSidebar';
import { ROUTES } from '../routes';

export const navigationLinks: NavigationSidebarLinks[] = [
  { name: 'Oden/Home', path: ROUTES.HOME, icon: Home },
  { name: 'JournalPage', path: ROUTES.JOURNAL, icon: Library },
  { name: 'Record', path: ROUTES.RECORDING, icon: MicSignal },
  { name: 'Settings', path: ROUTES.SETTINGS, icon: Settings },
];
