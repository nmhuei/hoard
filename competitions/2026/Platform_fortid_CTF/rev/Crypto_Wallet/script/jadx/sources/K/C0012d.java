package K;

import android.content.ClipData;
import android.net.Uri;
import android.os.Bundle;
import android.view.ContentInfo;
import android.view.View;
import java.util.Iterator;
import java.util.List;
import java.util.Locale;

/* JADX INFO: renamed from: K.d, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0012d implements InterfaceC0011c, InterfaceC0013e {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f440a;
    public Object b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int f441c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public int f442d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public Object f443e;
    public Cloneable f;

    public /* synthetic */ C0012d() {
        this.f440a = 0;
    }

    public void a(h0 h0Var, List list) {
        Iterator it = list.iterator();
        while (it.hasNext()) {
            V v2 = (V) it.next();
            if ((v2.f421a.c() & 8) != 0) {
                ((View) this.f443e).setTranslationY(p018l0.a.c(this.f442d, 0, v2.f421a.b()));
                return;
            }
        }
    }

    @Override // K.InterfaceC0011c
    public void b(Bundle bundle) {
        this.f = bundle;
    }

    @Override // K.InterfaceC0011c
    public void e(Uri uri) {
        this.f443e = uri;
    }

    @Override // K.InterfaceC0013e
    public int f() {
        return this.f441c;
    }

    @Override // K.InterfaceC0013e
    public ClipData i() {
        return (ClipData) this.b;
    }

    @Override // K.InterfaceC0011c
    public C0014f m() {
        return new C0014f(new C0012d(this));
    }

    @Override // K.InterfaceC0013e
    public int r() {
        return this.f442d;
    }

    public String toString() {
        String strValueOf;
        String str;
        switch (this.f440a) {
            case 1:
                StringBuilder sb = new StringBuilder("ContentInfoCompat{clip=");
                sb.append(((ClipData) this.b).getDescription());
                sb.append(", source=");
                int i2 = this.f441c;
                if (i2 == 0) {
                    strValueOf = "SOURCE_APP";
                } else if (i2 == 1) {
                    strValueOf = "SOURCE_CLIPBOARD";
                } else if (i2 == 2) {
                    strValueOf = "SOURCE_INPUT_METHOD";
                } else if (i2 == 3) {
                    strValueOf = "SOURCE_DRAG_AND_DROP";
                } else if (i2 != 4) {
                    strValueOf = i2 != 5 ? String.valueOf(i2) : "SOURCE_PROCESS_TEXT";
                } else {
                    strValueOf = "SOURCE_AUTOFILL";
                }
                sb.append(strValueOf);
                sb.append(", flags=");
                int i3 = this.f442d;
                sb.append((i3 & 1) != 0 ? "FLAG_CONVERT_TO_PLAIN_TEXT" : String.valueOf(i3));
                Uri uri = (Uri) this.f443e;
                if (uri == null) {
                    str = "";
                } else {
                    str = ", hasLinkUri(" + uri.toString().length() + ")";
                }
                sb.append(str);
                sb.append(((Bundle) this.f) != null ? ", hasExtras" : "");
                sb.append("}");
                return sb.toString();
            default:
                return super.toString();
        }
    }

    @Override // K.InterfaceC0013e
    public ContentInfo v() {
        return null;
    }

    @Override // K.InterfaceC0011c
    public void x(int i2) {
        this.f442d = i2;
    }

    /* JADX WARN: Type inference failed for: r0v2, types: [int[], java.lang.Cloneable] */
    public C0012d(View view) {
        this.f440a = 2;
        this.f = new int[2];
        this.f443e = view;
    }

    public C0012d(C0012d c0012d) {
        this.f440a = 1;
        ClipData clipData = (ClipData) c0012d.b;
        clipData.getClass();
        this.b = clipData;
        int i2 = c0012d.f441c;
        if (i2 < 0) {
            Locale locale = Locale.US;
            throw new IllegalArgumentException("source is out of range of [0, 5] (too low)");
        }
        if (i2 <= 5) {
            this.f441c = i2;
            int i3 = c0012d.f442d;
            if ((i3 & 1) == i3) {
                this.f442d = i3;
                this.f443e = (Uri) c0012d.f443e;
                this.f = (Bundle) c0012d.f;
                return;
            } else {
                throw new IllegalArgumentException("Requested flags 0x" + Integer.toHexString(i3) + ", but only 0x" + Integer.toHexString(1) + " are allowed");
            }
        }
        Locale locale2 = Locale.US;
        throw new IllegalArgumentException("source is out of range of [0, 5] (too high)");
    }
}
