package N;

import Z.C0055w;
import Z.g0;
import Z.h0;
import android.os.Parcel;
import android.os.Parcelable;
import androidx.fragment.app.C0060b;
import androidx.fragment.app.C0061c;
import androidx.fragment.app.D;
import androidx.fragment.app.H;
import androidx.fragment.app.K;
import androidx.versionedparcelable.ParcelImpl;
import com.google.android.material.datepicker.o;
import java.util.ArrayList;
import p013j.O;

/* JADX INFO: loaded from: classes.dex */
public final class h implements Parcelable.Creator {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f531a;

    @Override // android.os.Parcelable.Creator
    public final Object createFromParcel(Parcel parcel) {
        switch (this.f531a) {
            case 0:
                i iVar = new i(parcel);
                iVar.g = parcel.readInt();
                return iVar;
            case 1:
                C0055w c0055w = new C0055w();
                c0055w.g = parcel.readInt();
                c0055w.f857h = parcel.readInt();
                c0055w.f858i = parcel.readInt() == 1;
                return c0055w;
            case 2:
                g0 g0Var = new g0();
                g0Var.g = parcel.readInt();
                g0Var.f750h = parcel.readInt();
                g0Var.f752j = parcel.readInt() == 1;
                int i2 = parcel.readInt();
                if (i2 > 0) {
                    int[] iArr = new int[i2];
                    g0Var.f751i = iArr;
                    parcel.readIntArray(iArr);
                }
                return g0Var;
            case 3:
                h0 h0Var = new h0();
                h0Var.g = parcel.readInt();
                h0Var.f757h = parcel.readInt();
                int i3 = parcel.readInt();
                h0Var.f758i = i3;
                if (i3 > 0) {
                    int[] iArr2 = new int[i3];
                    h0Var.f759j = iArr2;
                    parcel.readIntArray(iArr2);
                }
                int i4 = parcel.readInt();
                h0Var.f760k = i4;
                if (i4 > 0) {
                    int[] iArr3 = new int[i4];
                    h0Var.f761l = iArr3;
                    parcel.readIntArray(iArr3);
                }
                h0Var.f763n = parcel.readInt() == 1;
                h0Var.f764o = parcel.readInt() == 1;
                h0Var.f765p = parcel.readInt() == 1;
                h0Var.f762m = parcel.readArrayList(g0.class.getClassLoader());
                return h0Var;
            case 4:
                return new androidx.activity.result.a(parcel);
            case 5:
                return new C0060b(parcel);
            case 6:
                return new C0061c(parcel);
            case 7:
                D d2 = new D();
                d2.g = parcel.readString();
                d2.f1231h = parcel.readInt();
                return d2;
            case 8:
                H h2 = new H();
                h2.f1275k = null;
                h2.f1276l = new ArrayList();
                h2.f1277m = new ArrayList();
                h2.g = parcel.createStringArrayList();
                h2.f1272h = parcel.createStringArrayList();
                h2.f1273i = (C0060b[]) parcel.createTypedArray(C0060b.CREATOR);
                h2.f1274j = parcel.readInt();
                h2.f1275k = parcel.readString();
                h2.f1276l = parcel.createStringArrayList();
                h2.f1277m = parcel.createTypedArrayList(C0061c.CREATOR);
                h2.f1278n = parcel.createTypedArrayList(D.CREATOR);
                return h2;
            case 9:
                return new K(parcel);
            case 10:
                return new com.google.android.material.datepicker.b((o) parcel.readParcelable(o.class.getClassLoader()), (o) parcel.readParcelable(o.class.getClassLoader()), (com.google.android.material.datepicker.d) parcel.readParcelable(com.google.android.material.datepicker.d.class.getClassLoader()), (o) parcel.readParcelable(o.class.getClassLoader()), parcel.readInt());
            case 11:
                return new com.google.android.material.datepicker.d(parcel.readLong());
            case 12:
                return o.a(parcel.readInt(), parcel.readInt());
            case 13:
                return new ParcelImpl(parcel);
            case 14:
                O o2 = new O(parcel);
                o2.g = parcel.readByte() != 0;
                return o2;
            default:
                p033t0.b bVar = new p033t0.b(parcel);
                bVar.g = ((Integer) parcel.readValue(p033t0.b.class.getClassLoader())).intValue();
                return bVar;
        }
    }

    @Override // android.os.Parcelable.Creator
    public final Object[] newArray(int i2) {
        switch (this.f531a) {
            case 0:
                return new i[i2];
            case 1:
                return new C0055w[i2];
            case 2:
                return new g0[i2];
            case 3:
                return new h0[i2];
            case 4:
                return new androidx.activity.result.a[i2];
            case 5:
                return new C0060b[i2];
            case 6:
                return new C0061c[i2];
            case 7:
                return new D[i2];
            case 8:
                return new H[i2];
            case 9:
                return new K[i2];
            case 10:
                return new com.google.android.material.datepicker.b[i2];
            case 11:
                return new com.google.android.material.datepicker.d[i2];
            case 12:
                return new o[i2];
            case 13:
                return new ParcelImpl[i2];
            case 14:
                return new O[i2];
            default:
                return new p033t0.b[i2];
        }
    }
}
