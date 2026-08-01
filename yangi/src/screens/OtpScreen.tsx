import React, { useState } from 'react';
import { Alert, StyleSheet, Text, TextInput, View } from 'react-native';
import { NativeStackScreenProps } from '@react-navigation/native-stack';
import { Button } from '../components/Button';
import { Screen } from '../components/Screen';
import { useApp } from '../context/AppContext';
import { RootStackParamList } from '../navigation/types';
import { colors, radii, spacing } from '../theme';

type Props = NativeStackScreenProps<RootStackParamList, 'Otp'>;

export function OtpScreen({ navigation, route }: Props) {
  const { confirmOtp, lastOtpDemo } = useApp();
  const [code, setCode] = useState('');
  const [loading, setLoading] = useState(false);

  const onVerify = async () => {
    setLoading(true);
    try {
      const ok = await confirmOtp(route.params.phone, code);
      if (!ok) {
        Alert.alert('Kod noto‘g‘ri', 'SMS kodini tekshirib qayta urinib ko‘ring');
        return;
      }
      navigation.replace('RoleSetup');
    } finally {
      setLoading(false);
    }
  };

  return (
    <Screen scroll>
      <Text style={styles.kicker}>SMS tasdiqlash</Text>
      <Text style={styles.title}>6 xonali kod</Text>
      <Text style={styles.sub}>{route.params.phone} raqamiga yuborildi</Text>
      {lastOtpDemo ? (
        <View style={styles.demo}>
          <Text style={styles.demoLabel}>Demo rejim (SMS gateway ulanmaguncha)</Text>
          <Text style={styles.demoCode}>{lastOtpDemo}</Text>
        </View>
      ) : null}
      <TextInput
        value={code}
        onChangeText={setCode}
        keyboardType="number-pad"
        maxLength={6}
        placeholder="• • • • • •"
        placeholderTextColor={colors.inkMuted}
        style={styles.input}
      />
      <Button title="Tasdiqlash" onPress={onVerify} loading={loading} disabled={code.length < 6} />
    </Screen>
  );
}

const styles = StyleSheet.create({
  kicker: {
    marginTop: spacing.xl,
    color: colors.trust,
    fontWeight: '700',
  },
  title: {
    marginTop: spacing.sm,
    fontSize: 32,
    fontWeight: '800',
    color: colors.ink,
  },
  sub: {
    marginTop: spacing.sm,
    marginBottom: spacing.lg,
    color: colors.inkMuted,
  },
  demo: {
    backgroundColor: colors.trustSoft,
    borderRadius: radii.md,
    padding: spacing.md,
    marginBottom: spacing.lg,
  },
  demoLabel: { color: colors.trust, marginBottom: 4 },
  demoCode: { fontSize: 28, fontWeight: '800', color: colors.ink, letterSpacing: 4 },
  input: {
    backgroundColor: colors.white,
    borderRadius: radii.md,
    borderWidth: 1,
    borderColor: colors.line,
    paddingHorizontal: spacing.md,
    paddingVertical: 18,
    fontSize: 28,
    letterSpacing: 8,
    textAlign: 'center',
    marginBottom: spacing.lg,
    color: colors.ink,
  },
});
