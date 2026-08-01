import React from 'react';
import { Pressable, StyleSheet, Text, View } from 'react-native';
import { formatPrice } from '../data/plans';
import { Plan } from '../types';
import { colors, radii, spacing } from '../theme';
import { Button } from './Button';

interface Props {
  plan: Plan;
  onSelect: () => void;
  selected?: boolean;
}

export function PlanCard({ plan, onSelect, selected }: Props) {
  return (
    <Pressable
      onPress={onSelect}
      style={[styles.card, plan.highlight && styles.highlight, selected && styles.selected]}
    >
      <View style={styles.row}>
        <Text style={styles.name}>{plan.name}</Text>
        {plan.highlight ? <Text style={styles.badge}>Tavsiya</Text> : null}
      </View>
      <Text style={styles.price}>
        {formatPrice(plan.priceUzs)}
        {plan.period !== 'bepul' ? ` / ${plan.period}` : ''}
      </Text>
      <Text style={styles.audience}>{plan.audience}</Text>
      {plan.features.map((f) => (
        <Text key={f} style={styles.feature}>
          · {f}
        </Text>
      ))}
      <Button
        title={plan.priceUzs === 0 ? 'Joriy tarif' : 'Tanlash'}
        onPress={onSelect}
        variant={plan.highlight ? 'primary' : 'secondary'}
        style={{ marginTop: spacing.md }}
      />
    </Pressable>
  );
}

const styles = StyleSheet.create({
  card: {
    backgroundColor: colors.white,
    borderRadius: radii.lg,
    padding: spacing.lg,
    marginBottom: spacing.md,
    borderWidth: 1,
    borderColor: colors.line,
  },
  highlight: {
    borderColor: colors.bloodSoft,
    backgroundColor: '#FFF8F8',
  },
  selected: {
    borderColor: colors.blood,
  },
  row: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
  },
  name: {
    fontSize: 20,
    fontWeight: '800',
    color: colors.ink,
  },
  badge: {
    backgroundColor: colors.blood,
    color: colors.white,
    overflow: 'hidden',
    paddingHorizontal: 10,
    paddingVertical: 4,
    borderRadius: 999,
    fontSize: 12,
    fontWeight: '700',
  },
  price: {
    marginTop: 8,
    fontSize: 18,
    fontWeight: '700',
    color: colors.blood,
  },
  audience: {
    marginTop: 4,
    marginBottom: spacing.sm,
    color: colors.inkMuted,
  },
  feature: {
    color: colors.ink,
    lineHeight: 22,
    fontSize: 14,
  },
});
