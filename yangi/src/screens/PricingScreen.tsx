import React from 'react';
import { Alert, StyleSheet, Text } from 'react-native';
import { NativeStackScreenProps } from '@react-navigation/native-stack';
import { PlanCard } from '../components/PlanCard';
import { Screen } from '../components/Screen';
import { useApp } from '../context/AppContext';
import { PLANS, formatPrice } from '../data/plans';
import { RootStackParamList } from '../navigation/types';
import { PlanId } from '../types';
import { colors, spacing } from '../theme';

type Props = NativeStackScreenProps<RootStackParamList, 'Pricing'>;

export function PricingScreen({ navigation }: Props) {
  const { user, applyPlan } = useApp();

  const onSelect = async (planId: PlanId) => {
    if (planId === 'free') {
      Alert.alert('Asosiy', 'Siz allaqachon bepul tarifdasiz yoki unga qaytishingiz mumkin.');
      return;
    }
    if (planId === 'boost') {
      Alert.alert(
        'Tezlashtirish',
        'Boost so‘rov yaratishda yoki matching ekranida yoqiladi.',
        [{ text: 'OK', onPress: () => navigation.goBack() }],
      );
      return;
    }
    const plan = PLANS.find((p) => p.id === planId);
    Alert.alert(
      plan?.name || 'Tarif',
      `${formatPrice(plan?.priceUzs || 0)} — demo to‘lovni tasdiqlaysizmi?\n\n(Keyinroq Payme / Click ulanadi)`,
      [
        { text: 'Bekor', style: 'cancel' },
        {
          text: 'To‘lash',
          onPress: async () => {
            await applyPlan(planId);
            Alert.alert('Muvaffaqiyat', `${plan?.name} faollashtirildi`);
            if (navigation.canGoBack()) navigation.goBack();
          },
        },
      ],
    );
  };

  return (
    <Screen scroll>
      <Text style={styles.kicker}>Pullik model</Text>
      <Text style={styles.title}>Hayotni saqlash — bepul asos</Text>
      <Text style={styles.sub}>
        Shoshilinch bemor so‘rovi asosiy rejimda bepul. Daromad shifoxona obunasi, tezlashtirish
        va donor plus orqali.
      </Text>
      {user ? (
        <Text style={styles.current}>Joriy tarif: {user.plan}</Text>
      ) : null}
      {PLANS.map((plan) => (
        <PlanCard key={plan.id} plan={plan} onSelect={() => onSelect(plan.id)} />
      ))}
    </Screen>
  );
}

const styles = StyleSheet.create({
  kicker: {
    marginTop: spacing.lg,
    color: colors.gold,
    fontWeight: '700',
  },
  title: {
    marginTop: 4,
    fontSize: 28,
    fontWeight: '800',
    color: colors.ink,
  },
  sub: {
    marginTop: spacing.sm,
    marginBottom: spacing.lg,
    color: colors.inkMuted,
    lineHeight: 22,
  },
  current: {
    marginBottom: spacing.md,
    fontWeight: '700',
    color: colors.trust,
  },
});
