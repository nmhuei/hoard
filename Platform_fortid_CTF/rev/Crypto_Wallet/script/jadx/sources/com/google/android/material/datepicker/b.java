package com.google.android.material.datepicker;

import android.os.Parcel;
import android.os.Parcelable;
import java.util.Arrays;
import java.util.Objects;

/* JADX INFO: loaded from: classes.dex */
public final class b implements Parcelable {
    public static final Parcelable.Creator<b> CREATOR = new N.h(10);
    public final o g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final o f1758h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final d f1759i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final o f1760j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final int f1761k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public final int f1762l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public final int f1763m;

    public b(o oVar, o oVar2, d dVar, o oVar3, int i2) {
        Objects.requireNonNull(oVar, "start cannot be null");
        Objects.requireNonNull(oVar2, "end cannot be null");
        Objects.requireNonNull(dVar, "validator cannot be null");
        this.g = oVar;
        this.f1758h = oVar2;
        this.f1760j = oVar3;
        this.f1761k = i2;
        this.f1759i = dVar;
        if (oVar3 != null && oVar.g.compareTo(oVar3.g) > 0) {
            throw new IllegalArgumentException("start Month cannot be after current Month");
        }
        if (oVar3 != null && oVar3.g.compareTo(oVar2.g) > 0) {
            throw new IllegalArgumentException("current Month cannot be after end Month");
        }
        if (i2 < 0 || i2 > w.c(null).getMaximum(7)) {
            throw new IllegalArgumentException("firstDayOfWeek is not valid");
        }
        this.f1763m = oVar.d(oVar2) + 1;
        this.f1762l = (oVar2.f1811i - oVar.f1811i) + 1;
    }

    @Override // android.os.Parcelable
    public final int describeContents() {
        return 0;
    }

    public final boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        if (!(obj instanceof b)) {
            return false;
        }
        b bVar = (b) obj;
        return this.g.equals(bVar.g) && this.f1758h.equals(bVar.f1758h) && Objects.equals(this.f1760j, bVar.f1760j) && this.f1761k == bVar.f1761k && this.f1759i.equals(bVar.f1759i);
    }

    public final int hashCode() {
        return Arrays.hashCode(new Object[]{this.g, this.f1758h, this.f1760j, Integer.valueOf(this.f1761k), this.f1759i});
    }

    @Override // android.os.Parcelable
    public final void writeToParcel(Parcel parcel, int i2) {
        parcel.writeParcelable(this.g, 0);
        parcel.writeParcelable(this.f1758h, 0);
        parcel.writeParcelable(this.f1760j, 0);
        parcel.writeParcelable(this.f1759i, 0);
        parcel.writeInt(this.f1761k);
    }
}
