package p026p0;

import G0.d;
import O.b;
import android.os.Parcel;
import android.os.Parcelable;
import android.view.AbsSavedState;
import com.google.android.material.bottomsheet.BottomSheetBehavior;

/* JADX INFO: loaded from: classes.dex */
public final class a extends b {
    public static final Parcelable.Creator<a> CREATOR = new d(5);

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final int f2924i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final int f2925j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final boolean f2926k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public final boolean f2927l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public final boolean f2928m;

    public a(Parcel parcel, ClassLoader classLoader) {
        super(parcel, classLoader);
        this.f2924i = parcel.readInt();
        this.f2925j = parcel.readInt();
        this.f2926k = parcel.readInt() == 1;
        this.f2927l = parcel.readInt() == 1;
        this.f2928m = parcel.readInt() == 1;
    }

    @Override // O.b, android.os.Parcelable
    public final void writeToParcel(Parcel parcel, int i2) {
        super.writeToParcel(parcel, i2);
        parcel.writeInt(this.f2924i);
        parcel.writeInt(this.f2925j);
        parcel.writeInt(this.f2926k ? 1 : 0);
        parcel.writeInt(this.f2927l ? 1 : 0);
        parcel.writeInt(this.f2928m ? 1 : 0);
    }

    public a(AbsSavedState absSavedState, BottomSheetBehavior bottomSheetBehavior) {
        super(absSavedState);
        this.f2924i = bottomSheetBehavior.f1663L;
        this.f2925j = bottomSheetBehavior.f1685e;
        this.f2926k = bottomSheetBehavior.b;
        this.f2927l = bottomSheetBehavior.f1660I;
        this.f2928m = bottomSheetBehavior.f1661J;
    }
}
