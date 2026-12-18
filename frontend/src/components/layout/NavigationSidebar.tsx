import { type LucideIcon } from 'lucide-react';
import { NavLink } from 'react-router-dom';
import './NavigationSidebar.css';

export type NavigationSidebarLinks = {
  name: string;
  path: string;
  icon: LucideIcon;
};

type Props = {
  links: NavigationSidebarLinks[];
};

function NavigationSidebar({ links }: Props) {
  return (
    <nav className="navsidebar">
      <div className="navsidebar-links">
        {links.map(({ name, path, icon: Icon }) => (
          <NavLink key={name} to={path} end={path === '/'} className="navsidebar-link">
            <Icon size={20} />
            <span>{name}</span>
          </NavLink>
        ))}
      </div>
    </nav>
  );
}

export default NavigationSidebar;
