package C;

import android.graphics.Path;
import android.util.Log;

/* JADX INFO: loaded from: classes.dex */
public final class f {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public char f49a;
    public final float[] b;

    public f(char c2, float[] fArr) {
        this.f49a = c2;
        this.b = fArr;
    }

    public static void a(Path path, float f, float f2, float f3, float f4, float f5, float f6, float f7, boolean z2, boolean z3) {
        double d2;
        double d3;
        double radians = Math.toRadians(f7);
        double dCos = Math.cos(radians);
        double dSin = Math.sin(radians);
        double d4 = f;
        double d5 = f2;
        double d6 = (d5 * dSin) + (d4 * dCos);
        double d7 = d4;
        double d8 = f5;
        double d9 = d6 / d8;
        double d10 = f6;
        double d11 = ((d5 * dCos) + (((double) (-f)) * dSin)) / d10;
        double d12 = d5;
        double d13 = f4;
        double d14 = ((d13 * dSin) + (((double) f3) * dCos)) / d8;
        double d15 = ((d13 * dCos) + (((double) (-f3)) * dSin)) / d10;
        double d16 = d9 - d14;
        double d17 = d11 - d15;
        double d18 = (d9 + d14) / 2.0d;
        double d19 = (d11 + d15) / 2.0d;
        double d20 = (d17 * d17) + (d16 * d16);
        if (d20 == 0.0d) {
            Log.w("PathParser", " Points are coincident");
            return;
        }
        double d21 = (1.0d / d20) - 0.25d;
        if (d21 < 0.0d) {
            Log.w("PathParser", "Points are too far apart " + d20);
            float fSqrt = (float) (Math.sqrt(d20) / 1.99999d);
            a(path, f, f2, f3, f4, f5 * fSqrt, f6 * fSqrt, f7, z2, z3);
            return;
        }
        double dSqrt = Math.sqrt(d21);
        double d22 = d16 * dSqrt;
        double d23 = dSqrt * d17;
        if (z2 == z3) {
            d2 = d18 - d23;
            d3 = d19 + d22;
        } else {
            d2 = d18 + d23;
            d3 = d19 - d22;
        }
        double dAtan2 = Math.atan2(d11 - d3, d9 - d2);
        double dAtan3 = Math.atan2(d15 - d3, d14 - d2) - dAtan2;
        if (z3 != (dAtan3 >= 0.0d)) {
            dAtan3 = dAtan3 > 0.0d ? dAtan3 - 6.283185307179586d : dAtan3 + 6.283185307179586d;
        }
        double d24 = d2 * d8;
        double d25 = d3 * d10;
        double d26 = (d24 * dCos) - (d25 * dSin);
        double d27 = (d25 * dCos) + (d24 * dSin);
        int iCeil = (int) Math.ceil(Math.abs((dAtan3 * 4.0d) / 3.141592653589793d));
        double dCos2 = Math.cos(radians);
        double dSin2 = Math.sin(radians);
        double dCos3 = Math.cos(dAtan2);
        double dSin3 = Math.sin(dAtan2);
        double d28 = -d8;
        double d29 = d28 * dCos2;
        double d30 = d10 * dSin2;
        double d31 = (d29 * dSin3) - (d30 * dCos3);
        double d32 = d28 * dSin2;
        double d33 = d10 * dCos2;
        double d34 = (dCos3 * d33) + (dSin3 * d32);
        double d35 = d33;
        double d36 = dAtan3 / ((double) iCeil);
        int i2 = 0;
        while (i2 < iCeil) {
            double d37 = dAtan2 + d36;
            double dSin4 = Math.sin(d37);
            double dCos4 = Math.cos(d37);
            double d38 = d36;
            double d39 = (((d8 * dCos2) * dCos4) + d26) - (d30 * dSin4);
            double d40 = d35;
            double d41 = d26;
            double d42 = (d40 * dSin4) + (d8 * dSin2 * dCos4) + d27;
            double d43 = (d29 * dSin4) - (d30 * dCos4);
            double d44 = (dCos4 * d40) + (dSin4 * d32);
            double d45 = d37 - dAtan2;
            double dTan = Math.tan(d45 / 2.0d);
            double dSqrt2 = ((Math.sqrt(((dTan * 3.0d) * dTan) + 4.0d) - 1.0d) * Math.sin(d45)) / 3.0d;
            path.rLineTo(0.0f, 0.0f);
            path.cubicTo((float) ((d31 * dSqrt2) + d7), (float) ((d34 * dSqrt2) + d12), (float) (d39 - (dSqrt2 * d43)), (float) (d42 - (dSqrt2 * d44)), (float) d39, (float) d42);
            i2++;
            dAtan2 = d37;
            d32 = d32;
            dCos2 = dCos2;
            iCeil = iCeil;
            d34 = d44;
            d8 = d8;
            d31 = d43;
            d7 = d39;
            d12 = d42;
            d26 = d41;
            d36 = d38;
            d35 = d40;
        }
    }

    public static void b(f[] fVarArr, Path path) {
        int i2;
        int i3;
        float f;
        float f2;
        float f3;
        float f4;
        float f5;
        float f6;
        float f7;
        float f8;
        float f9;
        float f10;
        float f11;
        float f12;
        f[] fVarArr2 = fVarArr;
        int i4 = 6;
        float[] fArr = new float[6];
        int length = fVarArr2.length;
        int i5 = 0;
        char c2 = 'm';
        while (i5 < length) {
            f fVar = fVarArr2[i5];
            char c3 = fVar.f49a;
            float f13 = fArr[0];
            float f14 = fArr[1];
            float f15 = fArr[2];
            float f16 = fArr[3];
            float f17 = fArr[4];
            float f18 = fArr[5];
            switch (c3) {
                case 'A':
                case 'a':
                    i2 = 7;
                    break;
                case 'C':
                case 'c':
                    i2 = i4;
                    break;
                case 'H':
                case 'V':
                case 'h':
                case 'v':
                    i2 = 1;
                    break;
                case 'Q':
                case 'S':
                case 'q':
                case 's':
                    i2 = 4;
                    break;
                case 'Z':
                case 'z':
                    path.close();
                    path.moveTo(f17, f18);
                    f13 = f17;
                    f15 = f13;
                    f14 = f18;
                    f16 = f14;
                default:
                    i2 = 2;
                    break;
            }
            float f19 = f17;
            float f20 = f18;
            float f21 = f13;
            float f22 = f14;
            int i6 = 0;
            while (true) {
                float[] fArr2 = fVar.b;
                if (i6 < fArr2.length) {
                    if (c3 != 'A') {
                        if (c3 != 'C') {
                            if (c3 == 'H') {
                                i3 = i6;
                                c3 = c3;
                                i5 = i5;
                                length = length;
                                fVar = fVar;
                                path.lineTo(fArr2[i3], f22);
                                f21 = fArr2[i3];
                            } else if (c3 == 'Q') {
                                i3 = i6;
                                float f23 = fArr2[i3];
                                int i7 = i3 + 1;
                                float f24 = fArr2[i7];
                                int i8 = i3 + 2;
                                int i9 = i3 + 3;
                                path.quadTo(f23, f24, fArr2[i8], fArr2[i9]);
                                f = fArr2[i3];
                                f2 = fArr2[i7];
                                f21 = fArr2[i8];
                                f22 = fArr2[i9];
                            } else if (c3 == 'V') {
                                i3 = i6;
                                c3 = c3;
                                i5 = i5;
                                length = length;
                                fVar = fVar;
                                path.lineTo(f21, fArr2[i3]);
                                f22 = fArr2[i3];
                            } else if (c3 != 'a') {
                                if (c3 != 'c') {
                                    if (c3 != 'h') {
                                        if (c3 == 'q') {
                                            i3 = i6;
                                            float f25 = f22;
                                            float f26 = f21;
                                            int i10 = i3 + 1;
                                            int i11 = i3 + 2;
                                            int i12 = i3 + 3;
                                            path.rQuadTo(fArr2[i3], fArr2[i10], fArr2[i11], fArr2[i12]);
                                            float f27 = f26 + fArr2[i3];
                                            float f28 = fArr2[i10] + f25;
                                            float f29 = f26 + fArr2[i11];
                                            f22 = f25 + fArr2[i12];
                                            f16 = f28;
                                            f15 = f27;
                                            f21 = f29;
                                        } else if (c3 == 'v') {
                                            i3 = i6;
                                            path.rLineTo(0.0f, fArr2[i3]);
                                            f22 += fArr2[i3];
                                        } else if (c3 == 'L') {
                                            i3 = i6;
                                            int i13 = i3 + 1;
                                            path.lineTo(fArr2[i3], fArr2[i13]);
                                            f21 = fArr2[i3];
                                            f22 = fArr2[i13];
                                        } else if (c3 == 'M') {
                                            i3 = i6;
                                            f21 = fArr2[i3];
                                            f22 = fArr2[i3 + 1];
                                            if (i3 > 0) {
                                                path.lineTo(f21, f22);
                                            } else {
                                                path.moveTo(f21, f22);
                                                f20 = f22;
                                                f19 = f21;
                                            }
                                        } else if (c3 == 'S') {
                                            i3 = i6;
                                            float f30 = f22;
                                            float f31 = f21;
                                            if (c2 == 'c' || c2 == 's' || c2 == 'C' || c2 == 'S') {
                                                f7 = (f30 * 2.0f) - f16;
                                                f8 = (f31 * 2.0f) - f15;
                                            } else {
                                                f8 = f31;
                                                f7 = f30;
                                            }
                                            int i14 = i3 + 1;
                                            int i15 = i3 + 2;
                                            int i16 = i3 + 3;
                                            path.cubicTo(f8, f7, fArr2[i3], fArr2[i14], fArr2[i15], fArr2[i16]);
                                            float f32 = fArr2[i3];
                                            float f33 = fArr2[i14];
                                            f21 = fArr2[i15];
                                            f22 = fArr2[i16];
                                            f16 = f33;
                                            f15 = f32;
                                        } else if (c3 == 'T') {
                                            i3 = i6;
                                            float f34 = f22;
                                            float f35 = f21;
                                            if (c2 == 'q' || c2 == 't' || c2 == 'Q' || c2 == 'T') {
                                                f3 = (f35 * 2.0f) - f15;
                                                f4 = (f34 * 2.0f) - f16;
                                            } else {
                                                f3 = f35;
                                                f4 = f34;
                                            }
                                            int i17 = i3 + 1;
                                            path.quadTo(f3, f4, fArr2[i3], fArr2[i17]);
                                            f5 = fArr2[i3];
                                            f6 = fArr2[i17];
                                        } else if (c3 == 'l') {
                                            i3 = i6;
                                            int i18 = i3 + 1;
                                            path.rLineTo(fArr2[i3], fArr2[i18]);
                                            f21 += fArr2[i3];
                                            f22 += fArr2[i18];
                                        } else if (c3 == 'm') {
                                            i3 = i6;
                                            float f36 = fArr2[i3];
                                            f21 += f36;
                                            float f37 = fArr2[i3 + 1];
                                            f22 += f37;
                                            if (i3 > 0) {
                                                path.rLineTo(f36, f37);
                                            } else {
                                                path.rMoveTo(f36, f37);
                                                f20 = f22;
                                                f19 = f21;
                                            }
                                        } else if (c3 == 's') {
                                            if (c2 == 'c' || c2 == 's' || c2 == 'C' || c2 == 'S') {
                                                float f38 = f21 - f15;
                                                f9 = f22 - f16;
                                                f10 = f38;
                                            } else {
                                                f9 = 0.0f;
                                                f10 = 0.0f;
                                            }
                                            int i19 = i6 + 1;
                                            int i20 = i6 + 2;
                                            int i21 = i6 + 3;
                                            i3 = i6;
                                            float f39 = f22;
                                            float f40 = f21;
                                            path.rCubicTo(f10, f9, fArr2[i6], fArr2[i19], fArr2[i20], fArr2[i21]);
                                            f3 = f40 + fArr2[i3];
                                            f4 = f39 + fArr2[i19];
                                            f5 = f40 + fArr2[i20];
                                            f6 = fArr2[i21] + f39;
                                        } else if (c3 != 't') {
                                            i3 = i6;
                                        } else {
                                            if (c2 == 'q' || c2 == 't' || c2 == 'Q' || c2 == 'T') {
                                                f11 = f21 - f15;
                                                f12 = f22 - f16;
                                            } else {
                                                f12 = 0.0f;
                                                f11 = 0.0f;
                                            }
                                            int i22 = i6 + 1;
                                            path.rQuadTo(f11, f12, fArr2[i6], fArr2[i22]);
                                            float f41 = f11 + f21;
                                            float f42 = f12 + f22;
                                            f21 += fArr2[i6];
                                            f22 += fArr2[i22];
                                            f16 = f42;
                                            i3 = i6;
                                            f15 = f41;
                                        }
                                        fVar = fVar;
                                    } else {
                                        i3 = i6;
                                        path.rLineTo(fArr2[i3], 0.0f);
                                        f21 += fArr2[i3];
                                    }
                                    fVar = fVar;
                                } else {
                                    i3 = i6;
                                    float f43 = f22;
                                    float f44 = f21;
                                    int i23 = i3 + 2;
                                    int i24 = i3 + 3;
                                    int i25 = i3 + 4;
                                    int i26 = i3 + 5;
                                    path.rCubicTo(fArr2[i3], fArr2[i3 + 1], fArr2[i23], fArr2[i24], fArr2[i25], fArr2[i26]);
                                    f3 = f44 + fArr2[i23];
                                    f4 = f43 + fArr2[i24];
                                    f5 = f44 + fArr2[i25];
                                    f6 = fArr2[i26] + f43;
                                }
                                f16 = f4;
                                f15 = f3;
                                f21 = f5;
                                f22 = f6;
                                fVar = fVar;
                            } else {
                                i3 = i6;
                                float f45 = f22;
                                float f46 = f21;
                                int i27 = i3 + 5;
                                int i28 = i3 + 6;
                                a(path, f46, f45, fArr2[i27] + f46, fArr2[i28] + f45, fArr2[i3], fArr2[i3 + 1], fArr2[i3 + 2], fArr2[i3 + 3] != 0.0f, fArr2[i3 + 4] != 0.0f);
                                f21 = f46 + fArr2[i27];
                                f22 = f45 + fArr2[i28];
                            }
                            i6 = i3 + i2;
                            fVar = fVar;
                            length = length;
                            c2 = c3;
                            c3 = c2;
                            i5 = i5;
                        } else {
                            i3 = i6;
                            int i29 = i3 + 2;
                            int i30 = i3 + 3;
                            int i31 = i3 + 4;
                            int i32 = i3 + 5;
                            path.cubicTo(fArr2[i3], fArr2[i3 + 1], fArr2[i29], fArr2[i30], fArr2[i31], fArr2[i32]);
                            f21 = fArr2[i31];
                            f22 = fArr2[i32];
                            f = fArr2[i29];
                            f2 = fArr2[i30];
                        }
                        f15 = f;
                        f16 = f2;
                        i6 = i3 + i2;
                        fVar = fVar;
                        length = length;
                        c2 = c3;
                        c3 = c2;
                        i5 = i5;
                    } else {
                        i3 = i6;
                        int i33 = i3 + 5;
                        int i34 = i3 + 6;
                        a(path, f21, f22, fArr2[i33], fArr2[i34], fArr2[i3], fArr2[i3 + 1], fArr2[i3 + 2], fArr2[i3 + 3] != 0.0f, fArr2[i3 + 4] != 0.0f);
                        f21 = fArr2[i33];
                        f22 = fArr2[i34];
                    }
                    f16 = f22;
                    f15 = f21;
                    i6 = i3 + i2;
                    fVar = fVar;
                    length = length;
                    c2 = c3;
                    c3 = c2;
                    i5 = i5;
                }
            }
            fArr[0] = f21;
            fArr[1] = f22;
            fArr[2] = f15;
            fArr[3] = f16;
            fArr[4] = f19;
            fArr[5] = f20;
            c2 = fVar.f49a;
            i5++;
            fVarArr2 = fVarArr;
            length = length;
            i4 = 6;
        }
    }

    public f(f fVar) {
        this.f49a = fVar.f49a;
        float[] fArr = fVar.b;
        this.b = A.a.p(fArr, fArr.length);
    }
}
