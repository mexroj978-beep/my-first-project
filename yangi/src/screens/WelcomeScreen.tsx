import React, { useEffect, useRef } from 'react';
import { Animated, StyleSheet, Text, View } from 'react-native';
import { NativeStackScreenProps } from '@react-navigation/native-stack';
import { Button } from '../components/Button';
import { HeroHeader } from '../components/HeroHeader';
import { Screen } from '../components/Screen';
import { colors, spacing } from '../theme';
import { RootStackParamList } from '../navigation/types';

type Props = NativeStackScreenProps<RootStackParamList, 'Welcome'>;

export function WelcomeScreen({ navigation }: Props) {
  const pulse = useRef(new Animated.Value(1)).current;

  useEffect(() => {
    Animated.loop(
      Animated.sequence([
        Animated.timing(pulse, { toValue: 1.04, duration: 1200, useNativeDriver: true }),
        Animated.timing(pulse, { toValue: 1, duration: 1200, useNativeDriver: true }),
      ]),
    ).start();
  }, [pulse]);

  return (
    <Screen scroll contentStyle={{ paddingHorizontal: 0 }}>
      <HeroHeader
        title="Donorlar va bemorlarni bir joyda bog‘laymiz"
        subtitle="Qon guruhi va joylashuv bo‘yicha zudlik bilan mos donor toping."
      />
      <View style={styles.body}>
        <Animated.View style={[styles.stat, { transform: [{ scale: pulse }] }]}>
          <Text style={styles.statNum}>YAGI</Text>
          <Text style={styles.statText}>
            O‘zbekiston uchun yagona qon donorlari platformasi. SMS tasdiqlash, avtomatik
            xabarnoma, pullik tezlashtirish.
          </Text>
        </Animated.View>
        <Button title="Boshlash" onPress={() => navigation.navigate('PhoneAuth')} />
        <Button
          title="Tariflarni ko‘rish"
          variant="ghost"
          onPress={() => navigation.navigate('Pricing')}
          style={{ marginTop: spacing.sm }}
        />
      </View>
    </Screen>
  );
}

const styles = StyleSheet.create({
  body: {
    paddingHorizontal: spacing.lg,
    gap: spacing.md,
  },
  stat: {
    backgroundColor: colors.white,
    borderRadius: 24,
    padding: spacing.lg,
    borderWidth: 1,
    borderColor: colors.line,
    marginBottom: spacing.sm,
  },
  statNum: {
    fontSize: 28,
    fontWeight: '800',
    color: colors.blood,
    marginBottom: 8,
  },
  statText: {
    fontSize: 15,
    lineHeight: 23,
    color: colors.inkMuted,
  },
});
