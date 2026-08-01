import React from 'react';
import { Pressable, StyleSheet, Text, View } from 'react-native';
import { BLOOD_TYPES } from '../data/blood';
import { BloodType } from '../types';
import { colors, radii, spacing } from '../theme';

interface Props {
  value?: BloodType;
  onChange: (type: BloodType) => void;
}

export function BloodTypePicker({ value, onChange }: Props) {
  return (
    <View style={styles.wrap}>
      {BLOOD_TYPES.map((type) => {
        const active = value === type;
        return (
          <Pressable
            key={type}
            onPress={() => onChange(type)}
            style={[styles.chip, active && styles.chipActive]}
          >
            <Text style={[styles.label, active && styles.labelActive]}>{type}</Text>
          </Pressable>
        );
      })}
    </View>
  );
}

const styles = StyleSheet.create({
  wrap: {
    flexDirection: 'row',
    flexWrap: 'wrap',
    gap: spacing.sm,
  },
  chip: {
    width: '22%',
    minWidth: 68,
    paddingVertical: 12,
    borderRadius: radii.sm,
    backgroundColor: colors.white,
    borderWidth: 1,
    borderColor: colors.line,
    alignItems: 'center',
  },
  chipActive: {
    backgroundColor: colors.blood,
    borderColor: colors.blood,
  },
  label: {
    fontSize: 16,
    fontWeight: '700',
    color: colors.ink,
  },
  labelActive: {
    color: colors.white,
  },
});
