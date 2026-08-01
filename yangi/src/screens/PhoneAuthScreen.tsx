import React, { useState } from 'react';
import { Alert, StyleSheet, Text, TextInput, View } from 'react-native';
import { NativeStackScreenProps } from '@react-navigation/native-stack';
import { Button } from '../components/Button';
import { Screen } from '../components/Screen';
import { useApp } from '../context/AppContext';
import { RootStackParamList } from '../navigation/types';
import { colors, radii, spacing } from '../theme';

type Props = NativeStackScreenProps<RootStackParamList, 'PhoneAuth'>;

export function PhoneAuthScreen({ navigation }: Props) {
  const { sendLoginOtp } = useApp();
  const [phone, setPhone] = useState('+998');
  const [loading, setLoading] = useState(false);

  const onSend = async () => {
    if (phone.replace(/\D/g, '').length < 12) {
      Alert.alert('Telefon', 'To‘liq raqam kiriting: +998 XX XXX XX XX');
      return;
    }
    setLoading(true);
    try {
      const ok = await sendLoginOtp(phone);
      if (ok) navigation.navigate('Otp', { phone });
      else Alert.alert('Xato', 'SMS yuborilmadi');
    } finally {
      setLoading(false);
    }
  };

  return (
    <Screen scroll>
      <Text style={styles.kicker}>Xavfsiz kirish</Text>
      <Text style={styles.title}>Telefon raqamingiz</Text>
      <Text style={styles.sub}>
        Ishonchli SMS-tasdiqlash. Raqamingiz faqat donorlik va so‘rovlar uchun ishlatiladi.
      </Text>
      <View style={styles.field}>
        <Text style={styles.label}>Mobil raqam</Text>
        <TextInput
          value={phone}
          onChangeText={setPhone}
          keyboardType="phone-pad"
          placeholder="+998901234567"
          placeholderTextColor={colors.inkMuted}
          style={styles.input}
        />
      </View>
      <Button title="SMS kod olish" onPress={onSend} loading={loading} />
    </Screen>
  );
}

const styles = StyleSheet.create({
  kicker: {
    marginTop: spacing.xl,
    color: colors.trust,
    fontWeight: '700',
    letterSpacing: 0.5,
  },
  title: {
    marginTop: spacing.sm,
    fontSize: 32,
    fontWeight: '800',
    color: colors.ink,
  },
  sub: {
    marginTop: spacing.sm,
    marginBottom: spacing.xl,
    fontSize: 15,
    lineHeight: 22,
    color: colors.inkMuted,
  },
  field: { marginBottom: spacing.lg },
  label: {
    marginBottom: 8,
    fontWeight: '600',
    color: colors.ink,
  },
  input: {
    backgroundColor: colors.white,
    borderRadius: radii.md,
    borderWidth: 1,
    borderColor: colors.line,
    paddingHorizontal: spacing.md,
    paddingVertical: 16,
    fontSize: 18,
    color: colors.ink,
  },
});
