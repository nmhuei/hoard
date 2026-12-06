package C;

import H.l;
import android.content.ContentResolver;
import android.content.Context;
import android.content.res.Resources;
import android.graphics.Typeface;
import android.graphics.fonts.Font;
import android.graphics.fonts.FontFamily;
import android.graphics.fonts.FontStyle;
import android.os.ParcelFileDescriptor;
import android.util.Log;
import java.io.IOException;
import java.util.List;

/* JADX INFO: loaded from: classes.dex */
public final class k extends A.a {
    public static Font A0(FontFamily fontFamily, int i2) {
        FontStyle fontStyle = new FontStyle((i2 & 1) != 0 ? 700 : 400, (i2 & 2) != 0 ? 1 : 0);
        Font font = fontFamily.getFont(0);
        int iC0 = C0(fontStyle, font.getStyle());
        for (int i3 = 1; i3 < fontFamily.getSize(); i3++) {
            Font font2 = fontFamily.getFont(i3);
            int iC1 = C0(fontStyle, font2.getStyle());
            if (iC1 < iC0) {
                font = font2;
                iC0 = iC1;
            }
        }
        return font;
    }

    public static FontFamily B0(l[] lVarArr, ContentResolver contentResolver) {
        FontFamily.Builder builder = null;
        for (l lVar : lVarArr) {
            try {
                ParcelFileDescriptor parcelFileDescriptorOpenFileDescriptor = contentResolver.openFileDescriptor(lVar.f207a, "r", null);
                if (parcelFileDescriptorOpenFileDescriptor == null) {
                    if (parcelFileDescriptorOpenFileDescriptor != null) {
                    }
                } else {
                    try {
                        Font fontBuild = new Font.Builder(parcelFileDescriptorOpenFileDescriptor).setWeight(lVar.f208c).setSlant(lVar.f209d ? 1 : 0).setTtcIndex(lVar.b).build();
                        if (builder == null) {
                            builder = new FontFamily.Builder(fontBuild);
                        } else {
                            builder.addFont(fontBuild);
                        }
                    } catch (Throwable th) {
                        try {
                            parcelFileDescriptorOpenFileDescriptor.close();
                        } catch (Throwable th2) {
                            th.addSuppressed(th2);
                        }
                        throw th;
                    }
                }
                parcelFileDescriptorOpenFileDescriptor.close();
            } catch (IOException e2) {
                Log.w("TypefaceCompatApi29Impl", "Font load failed", e2);
            }
        }
        if (builder == null) {
            return null;
        }
        return builder.build();
    }

    public static int C0(FontStyle fontStyle, FontStyle fontStyle2) {
        return (Math.abs(fontStyle.getWeight() - fontStyle2.getWeight()) / 100) + (fontStyle.getSlant() == fontStyle2.getSlant() ? 0 : 2);
    }

    @Override // A.a
    public final l C(l[] lVarArr, int i2) {
        throw new RuntimeException("Do not use this function in API 29 or later.");
    }

    @Override // A.a
    public final Typeface u(Context context, B.f fVar, Resources resources, int i2) {
        try {
            FontFamily.Builder builder = null;
            for (B.g gVar : fVar.f14a) {
                try {
                    Font fontBuild = new Font.Builder(resources, gVar.f).setWeight(gVar.b).setSlant(gVar.f16c ? 1 : 0).setTtcIndex(gVar.f18e).setFontVariationSettings(gVar.f17d).build();
                    if (builder == null) {
                        builder = new FontFamily.Builder(fontBuild);
                    } else {
                        builder.addFont(fontBuild);
                    }
                } catch (IOException unused) {
                }
            }
            if (builder == null) {
                return null;
            }
            FontFamily fontFamilyBuild = builder.build();
            return new Typeface.CustomFallbackBuilder(fontFamilyBuild).setStyle(A0(fontFamilyBuild, i2).getStyle()).build();
        } catch (Exception e2) {
            Log.w("TypefaceCompatApi29Impl", "Font load failed", e2);
            return null;
        }
    }

    @Override // A.a
    public final Typeface v(Context context, l[] lVarArr, int i2) {
        try {
            FontFamily fontFamilyB0 = B0(lVarArr, context.getContentResolver());
            if (fontFamilyB0 == null) {
                return null;
            }
            return new Typeface.CustomFallbackBuilder(fontFamilyB0).setStyle(A0(fontFamilyB0, i2).getStyle()).build();
        } catch (Exception e2) {
            Log.w("TypefaceCompatApi29Impl", "Font load failed", e2);
            return null;
        }
    }

    @Override // A.a
    public final Typeface w(Context context, List list, int i2) {
        ContentResolver contentResolver = context.getContentResolver();
        try {
            FontFamily fontFamilyB0 = B0((l[]) list.get(0), contentResolver);
            if (fontFamilyB0 == null) {
                return null;
            }
            Typeface.CustomFallbackBuilder customFallbackBuilder = new Typeface.CustomFallbackBuilder(fontFamilyB0);
            for (int i3 = 1; i3 < list.size(); i3++) {
                FontFamily fontFamilyB1 = B0((l[]) list.get(i3), contentResolver);
                if (fontFamilyB1 != null) {
                    customFallbackBuilder.addCustomFallback(fontFamilyB1);
                }
            }
            return customFallbackBuilder.setStyle(A0(fontFamilyB0, i2).getStyle()).build();
        } catch (Exception e2) {
            Log.w("TypefaceCompatApi29Impl", "Font load failed", e2);
            return null;
        }
    }

    @Override // A.a
    public final Typeface x(Context context, Resources resources, int i2, String str, int i3) {
        try {
            Font fontBuild = new Font.Builder(resources, i2).build();
            return new Typeface.CustomFallbackBuilder(new FontFamily.Builder(fontBuild).build()).setStyle(fontBuild.getStyle()).build();
        } catch (Exception e2) {
            Log.w("TypefaceCompatApi29Impl", "Font load failed", e2);
            return null;
        }
    }
}
