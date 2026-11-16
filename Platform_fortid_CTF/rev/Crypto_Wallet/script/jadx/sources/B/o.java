package B;

import Z.i0;
import android.content.Context;
import android.content.res.Resources;
import android.graphics.Typeface;
import android.os.Handler;
import android.os.Looper;
import android.util.Log;
import android.util.TypedValue;
import java.io.IOException;
import java.util.WeakHashMap;
import org.xmlpull.v1.XmlPullParserException;

/* JADX INFO: loaded from: classes.dex */
public abstract class o {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public static final ThreadLocal f32a = new ThreadLocal();
    public static final WeakHashMap b = new WeakHashMap(0);

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public static final Object f33c = new Object();

    public static Typeface a(Context context, int i2) {
        if (context.isRestricted()) {
            return null;
        }
        return b(context, i2, new TypedValue(), 0, null, false, false);
    }

    /* JADX WARN: Code duplicated, block: B:38:0x00d8  */
    public static Typeface b(Context context, int i2, TypedValue typedValue, int i3, b bVar, boolean z2, boolean z3) {
        Resources resources = context.getResources();
        resources.getValue(i2, typedValue, true);
        CharSequence charSequence = typedValue.string;
        if (charSequence == null) {
            throw new Resources.NotFoundException("Resource \"" + resources.getResourceName(i2) + "\" (" + Integer.toHexString(i2) + ") is not a Font: " + typedValue);
        }
        String string = charSequence.toString();
        Typeface typefaceA = null;
        if (string.startsWith("res/")) {
            int i4 = typedValue.assetCookie;
            i0 i0Var = C.h.b;
            Typeface typefaceX = (Typeface) i0Var.f(C.h.b(resources, i2, string, i4, i3));
            if (typefaceX != null) {
                if (bVar != null) {
                    new Handler(Looper.getMainLooper()).post(new l(bVar, 0, typefaceX));
                }
            } else if (!z3) {
                try {
                    if (string.toLowerCase().endsWith(".xml")) {
                        e eVarI = b.i(resources.getXml(i2), resources);
                        if (eVarI == null) {
                            Log.e("ResourcesCompat", "Failed to find font-family tag");
                            if (bVar != null) {
                                bVar.a(-3);
                            }
                        } else {
                            typefaceA = C.h.a(context, eVarI, resources, i2, string, typedValue.assetCookie, i3, bVar, z2);
                        }
                    } else {
                        int i5 = typedValue.assetCookie;
                        typefaceX = C.h.f51a.x(context, resources, i2, string, i3);
                        if (typefaceX != null) {
                            i0Var.j(C.h.b(resources, i2, string, i5, i3), typefaceX);
                        }
                        if (bVar != null) {
                            if (typefaceX != null) {
                                new Handler(Looper.getMainLooper()).post(new l(bVar, 0, typefaceX));
                            } else {
                                bVar.a(-3);
                            }
                        }
                    }
                } catch (IOException e2) {
                    Log.e("ResourcesCompat", "Failed to read xml resource ".concat(string), e2);
                    if (bVar != null) {
                        bVar.a(-3);
                    }
                } catch (XmlPullParserException e3) {
                    Log.e("ResourcesCompat", "Failed to parse xml resource ".concat(string), e3);
                    if (bVar != null) {
                        bVar.a(-3);
                    }
                }
            }
            typefaceA = typefaceX;
        } else if (bVar != null) {
            bVar.a(-3);
        }
        if (typefaceA != null || bVar != null || z3) {
            return typefaceA;
        }
        throw new Resources.NotFoundException("Font resource ID #0x" + Integer.toHexString(i2) + " could not be retrieved.");
    }
}
