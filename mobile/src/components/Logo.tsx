import React from 'react';
import {Image} from 'react-native';
import logo from '../assets/logo-mark.png';

/** N3Agent 项目 Logo，使用统一图标资源以保证各端展示一致。 */
export function Logo({size}: {size: number}) {
  return <Image source={logo} style={{width: size, height: size}} resizeMode="contain" />;
}
