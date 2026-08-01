import React, { useEffect, useRef } from 'react';
import { Animated, StyleSheet, Text, View } from 'react-native';
import { LinearGradient } from 'expo-linear-gradient';
import { colors, radii, spacing } from '../theme';

interface Props {
  brand?: string;
  title: string;
  subtitle?: string;
  compact?: boolean;
}

export function HeroHeader({ brand = 'YAGI', title, subtitle, compact }: Props) {
  const fade = useRef(new Animated.Value(0)).current;
  const rise = useRef(new Animated.Value(18)).current;

  useEffect(() => {
    Animated.parallel([
      Animated.timing(fade, { toValue: 1, duration: 700, useNativeDriver: true }),
      Animated.timing(rise, { toValue: 0, duration: 700, useNativeDriver: true }),
    ]).start();
  }, [fade, rise]);

  return (
    <View style={[styles.wrap, compact && styles.compact]}>
      <LinearGradient
        colors={[colors.bloodDeep, colors.blood, '#A83A48']}
        start={{ x: 0, y: 0 }}
        end={{ x: 1, y: 1 }}
        style={StyleSheet.absoluteFill}
      />
      <View style={styles.blob} />
      <Animated.View style={{ opacity: fade, transform: [{ translateY: rise }] }}>
        <Text style={styles.brand}>{brand}</Text>
        <Text style={styles.title}>{title}</Text>
        {subtitle ? <Text style={styles.subtitle}>{subtitle}</Text> : null}
      </Animated.View>
    </View>
  );
}

const styles = StyleSheet.create({
  wrap: {
    marginHorizontal: -spacing.lg,
    marginBottom: spacing.lg,
    paddingHorizontal: spacing.lg,
    paddingTop: spacing.xl,
    paddingBottom: spacing.xxl,
    overflow: 'hidden',
    minHeight: 280,
    justifyContent: 'flex-end',
  },
  compact: {
    minHeight: 160,
    paddingBottom: spacing.lg,
  },
  blob: {
    position: 'absolute',
    right: -40,
    top: -20,
    width: 180,
    height: 180,
    borderRadius: 90,
    backgroundColor: 'rgba(255,255,255,0.08)',
  },
  brand: {
    fontSize: 42,
    fontWeight: '800',
    color: colors.white,
    letterSpacing: 1.5,
    marginBottom: spacing.sm,
  },
  title: {
    fontSize: 22,
    lineHeight: 30,
    fontWeight: '600',
    color: colors.white,
    maxWidth: 320,
  },
  subtitle: {
    marginTop: spacing.sm,
    fontSize: 15,
    lineHeight: 22,
    color: 'rgba(255,255,255,0.82)',
    maxWidth: 300,
  },
});
