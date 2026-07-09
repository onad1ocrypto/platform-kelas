from functools import wraps
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Kelas, Siswa, Tugas, Absensi, Nilai
from .forms import SiswaForm, TugasForm, AbsensiForm, NilaiForm


def blokir_demo(fungsi_view):
    """Decorator: tolak aksi tambah/edit/hapus kalau user adalah akun demo."""
    @wraps(fungsi_view)
    def wrapper(request, *args, **kwargs):
        if request.user.username == 'demo' and request.method == 'POST':
            messages.error(request, '🔒 Ini akun demo (read-only). Perubahan tidak bisa disimpan.')
            return redirect(request.META.get('HTTP_REFERER', 'daftar_kelas'))
        return fungsi_view(request, *args, **kwargs)
    return wrapper


def login_view(request):
    if request.user.is_authenticated:
        return redirect('daftar_kelas')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('daftar_kelas')
        else:
            messages.error(request, 'Username atau password salah.')

    return render(request, 'akademik/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required(login_url='login')
def daftar_kelas(request):
    semua_kelas = Kelas.objects.all()
    return render(request, 'akademik/daftar_kelas.html', {'semua_kelas': semua_kelas})


@login_required(login_url='login')
def detail_kelas(request, kelas_id):
    kelas = get_object_or_404(Kelas, id=kelas_id)
    siswa_list = kelas.siswa_kelas.all()
    tugas_list = kelas.tugas_kelas.all()
    return render(request, 'akademik/detail_kelas.html', {
        'kelas': kelas,
        'siswa_list': siswa_list,
        'tugas_list': tugas_list,
    })


@login_required(login_url='login')
def detail_siswa(request, siswa_id):
    import json
    siswa = get_object_or_404(Siswa, id=siswa_id)
    absensi_list = siswa.absensi_siswa.all().order_by('-tanggal')
    nilai_list = siswa.nilai_siswa.all().select_related('tugas').order_by('tugas__deadline')

    grafik_label = [n.tugas.judul for n in nilai_list if n.skor is not None]
    grafik_skor = [float(n.skor) for n in nilai_list if n.skor is not None]

    return render(request, 'akademik/detail_siswa.html', {
        'siswa': siswa,
        'absensi_list': absensi_list,
        'nilai_list': nilai_list,
        'grafik_label': json.dumps(grafik_label),
        'grafik_skor': json.dumps(grafik_skor),
    })


# ---------- SISWA ----------

@login_required(login_url='login')
@blokir_demo
def tambah_siswa(request, kelas_id):
    kelas = get_object_or_404(Kelas, id=kelas_id)
    if request.method == 'POST':
        form = SiswaForm(request.POST)
        if form.is_valid():
            siswa = form.save(commit=False)
            siswa.kelas = kelas
            siswa.save()
            messages.success(request, f'Siswa "{siswa.nama}" berhasil ditambahkan!')
            return redirect('detail_kelas', kelas_id=kelas.id)
    else:
        form = SiswaForm()
    return render(request, 'akademik/tambah_siswa.html', {'form': form, 'kelas': kelas})


@login_required(login_url='login')
@blokir_demo
def edit_siswa(request, siswa_id):
    siswa = get_object_or_404(Siswa, id=siswa_id)
    if request.method == 'POST':
        form = SiswaForm(request.POST, instance=siswa)
        if form.is_valid():
            form.save()
            messages.success(request, f'Data "{siswa.nama}" berhasil diperbarui!')
            return redirect('detail_siswa', siswa_id=siswa.id)
    else:
        form = SiswaForm(instance=siswa)
    return render(request, 'akademik/edit_siswa.html', {'form': form, 'siswa': siswa})


@login_required(login_url='login')
@blokir_demo
def hapus_siswa(request, siswa_id):
    siswa = get_object_or_404(Siswa, id=siswa_id)
    kelas_id = siswa.kelas.id
    if request.method == 'POST':
        nama = siswa.nama
        siswa.delete()
        messages.success(request, f'Siswa "{nama}" berhasil dihapus.')
        return redirect('detail_kelas', kelas_id=kelas_id)
    return render(request, 'akademik/konfirmasi_hapus.html', {
        'objek': siswa, 'nama_tampil': siswa.nama, 'url_batal': 'detail_siswa', 'id_batal': siswa.id
    })


# ---------- TUGAS ----------

@login_required(login_url='login')
@blokir_demo
def tambah_tugas(request, kelas_id):
    kelas = get_object_or_404(Kelas, id=kelas_id)
    if request.method == 'POST':
        form = TugasForm(request.POST)
        if form.is_valid():
            tugas = form.save(commit=False)
            tugas.kelas = kelas
            tugas.save()
            messages.success(request, f'Tugas "{tugas.judul}" berhasil ditambahkan!')
            return redirect('detail_kelas', kelas_id=kelas.id)
    else:
        form = TugasForm()
    return render(request, 'akademik/tambah_tugas.html', {'form': form, 'kelas': kelas})


@login_required(login_url='login')
@blokir_demo
def edit_tugas(request, tugas_id):
    tugas = get_object_or_404(Tugas, id=tugas_id)
    if request.method == 'POST':
        form = TugasForm(request.POST, instance=tugas)
        if form.is_valid():
            form.save()
            messages.success(request, f'Tugas "{tugas.judul}" berhasil diperbarui!')
            return redirect('detail_kelas', kelas_id=tugas.kelas.id)
    else:
        form = TugasForm(instance=tugas)
    return render(request, 'akademik/edit_tugas.html', {'form': form, 'tugas': tugas})


@login_required(login_url='login')
@blokir_demo
def hapus_tugas(request, tugas_id):
    tugas = get_object_or_404(Tugas, id=tugas_id)
    kelas_id = tugas.kelas.id
    if request.method == 'POST':
        judul = tugas.judul
        tugas.delete()
        messages.success(request, f'Tugas "{judul}" berhasil dihapus.')
        return redirect('detail_kelas', kelas_id=kelas_id)
    return render(request, 'akademik/konfirmasi_hapus.html', {
        'objek': tugas, 'nama_tampil': tugas.judul, 'url_batal': 'detail_kelas', 'id_batal': kelas_id
    })


# ---------- ABSENSI ----------

@login_required(login_url='login')
@blokir_demo
def catat_absensi(request, siswa_id):
    siswa = get_object_or_404(Siswa, id=siswa_id)
    if request.method == 'POST':
        form = AbsensiForm(request.POST)
        if form.is_valid():
            absensi, dibuat = Absensi.objects.update_or_create(
                siswa=siswa,
                tanggal=form.cleaned_data['tanggal'],
                defaults={'status': form.cleaned_data['status']}
            )
            messages.success(request, 'Absensi berhasil dicatat!')
            return redirect('detail_siswa', siswa_id=siswa.id)
    else:
        form = AbsensiForm()
    return render(request, 'akademik/catat_absensi.html', {'form': form, 'siswa': siswa})


@login_required(login_url='login')
@blokir_demo
def edit_absensi(request, absensi_id):
    absensi = get_object_or_404(Absensi, id=absensi_id)
    if request.method == 'POST':
        form = AbsensiForm(request.POST, instance=absensi)
        if form.is_valid():
            form.save()
            messages.success(request, 'Absensi berhasil diperbarui!')
            return redirect('detail_siswa', siswa_id=absensi.siswa.id)
    else:
        form = AbsensiForm(instance=absensi)
    return render(request, 'akademik/edit_absensi.html', {'form': form, 'absensi': absensi})


@login_required(login_url='login')
@blokir_demo
def hapus_absensi(request, absensi_id):
    absensi = get_object_or_404(Absensi, id=absensi_id)
    siswa_id = absensi.siswa.id
    if request.method == 'POST':
        absensi.delete()
        messages.success(request, 'Catatan absensi berhasil dihapus.')
        return redirect('detail_siswa', siswa_id=siswa_id)
    return render(request, 'akademik/konfirmasi_hapus.html', {
        'objek': absensi, 'nama_tampil': f"Absensi {absensi.tanggal}", 'url_batal': 'detail_siswa', 'id_batal': siswa_id
    })


# ---------- NILAI ----------

@login_required(login_url='login')
@blokir_demo
def input_nilai(request, siswa_id):
    siswa = get_object_or_404(Siswa, id=siswa_id)
    if request.method == 'POST':
        form = NilaiForm(request.POST, kelas=siswa.kelas)
        if form.is_valid():
            nilai, dibuat = Nilai.objects.update_or_create(
                siswa=siswa,
                tugas=form.cleaned_data['tugas'],
                defaults={
                    'skor': form.cleaned_data['skor'],
                    'catatan': form.cleaned_data['catatan'],
                }
            )
            messages.success(request, 'Nilai berhasil disimpan!')
            return redirect('detail_siswa', siswa_id=siswa.id)
    else:
        form = NilaiForm(kelas=siswa.kelas)
    return render(request, 'akademik/input_nilai.html', {'form': form, 'siswa': siswa})


@login_required(login_url='login')
@blokir_demo
def edit_nilai(request, nilai_id):
    nilai = get_object_or_404(Nilai, id=nilai_id)
    if request.method == 'POST':
        form = NilaiForm(request.POST, instance=nilai, kelas=nilai.siswa.kelas)
        if form.is_valid():
            form.save()
            messages.success(request, 'Nilai berhasil diperbarui!')
            return redirect('detail_siswa', siswa_id=nilai.siswa.id)
    else:
        form = NilaiForm(instance=nilai, kelas=nilai.siswa.kelas)
    return render(request, 'akademik/edit_nilai.html', {'form': form, 'nilai': nilai})


@login_required(login_url='login')
@blokir_demo
def hapus_nilai(request, nilai_id):
    nilai = get_object_or_404(Nilai, id=nilai_id)
    siswa_id = nilai.siswa.id
    if request.method == 'POST':
        nilai.delete()
        messages.success(request, 'Nilai berhasil dihapus.')
        return redirect('detail_siswa', siswa_id=siswa_id)
    return render(request, 'akademik/konfirmasi_hapus.html', {
        'objek': nilai, 'nama_tampil': f"Nilai {nilai.tugas.judul}", 'url_batal': 'detail_siswa', 'id_batal': siswa_id
    })


# ---------- EXPORT ----------

@login_required(login_url='login')
def export_nilai_excel(request, kelas_id):
    import openpyxl
    from openpyxl.styles import Font, PatternFill, Alignment
    from django.http import HttpResponse

    kelas = get_object_or_404(Kelas, id=kelas_id)
    siswa_list = kelas.siswa_kelas.all()
    tugas_list = kelas.tugas_kelas.all()

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Rekap Nilai"

    # Header
    header_fill = PatternFill(start_color="D81E5B", end_color="D81E5B", fill_type="solid")
    header_font = Font(color="FFFFFF", bold=True)

    ws.cell(row=1, column=1, value="Nama Siswa").fill = header_fill
    ws.cell(row=1, column=1).font = header_font
    ws.cell(row=1, column=2, value="NIS").fill = header_fill
    ws.cell(row=1, column=2).font = header_font

    kolom = 3
    for tugas in tugas_list:
        cell = ws.cell(row=1, column=kolom, value=tugas.judul)
        cell.fill = header_fill
        cell.font = header_font
        kolom += 1

    cell_rata = ws.cell(row=1, column=kolom, value="Rata-rata")
    cell_rata.fill = header_fill
    cell_rata.font = header_font

    # Isi data
    baris = 2
    for siswa in siswa_list:
        ws.cell(row=baris, column=1, value=siswa.nama)
        ws.cell(row=baris, column=2, value=siswa.nis)

        kolom = 3
        skor_list = []
        for tugas in tugas_list:
            nilai_obj = Nilai.objects.filter(siswa=siswa, tugas=tugas).first()
            skor = float(nilai_obj.skor) if nilai_obj and nilai_obj.skor is not None else None
            ws.cell(row=baris, column=kolom, value=skor if skor is not None else "-")
            if skor is not None:
                skor_list.append(skor)
            kolom += 1

        rata = round(sum(skor_list) / len(skor_list), 2) if skor_list else "-"
        ws.cell(row=baris, column=kolom, value=rata)
        baris += 1

    # Auto-width kolom
    for col in ws.columns:
        max_length = max(len(str(cell.value)) if cell.value else 0 for cell in col)
        ws.column_dimensions[col[0].column_letter].width = max_length + 4

    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = f'attachment; filename="Nilai_{kelas.nama_kelas}.xlsx"'
    wb.save(response)
    return response


@login_required(login_url='login')
def export_nilai_pdf(request, kelas_id):
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4, landscape
    from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.lib.units import cm
    from django.http import HttpResponse
    import io

    kelas = get_object_or_404(Kelas, id=kelas_id)
    siswa_list = kelas.siswa_kelas.all()
    tugas_list = kelas.tugas_kelas.all()

    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=landscape(A4), topMargin=1.5*cm, bottomMargin=1.5*cm)
    styles = getSampleStyleSheet()
    elemen = []

    judul = Paragraph(f"<b>Rekap Nilai - {kelas.nama_kelas}</b>", styles['Title'])
    elemen.append(judul)
    elemen.append(Spacer(1, 12))

    # Header tabel
    header = ["Nama Siswa", "NIS"] + [t.judul for t in tugas_list] + ["Rata-rata"]
    data_tabel = [header]

    for siswa in siswa_list:
        baris = [siswa.nama, siswa.nis]
        skor_list = []
        for tugas in tugas_list:
            nilai_obj = Nilai.objects.filter(siswa=siswa, tugas=tugas).first()
            skor = float(nilai_obj.skor) if nilai_obj and nilai_obj.skor is not None else None
            baris.append(str(skor) if skor is not None else "-")
            if skor is not None:
                skor_list.append(skor)
        rata = round(sum(skor_list) / len(skor_list), 2) if skor_list else "-"
        baris.append(str(rata))
        data_tabel.append(baris)

    tabel = Table(data_tabel, repeatRows=1)
    tabel.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#D81E5B')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f7e2ea')]),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    elemen.append(tabel)

    doc.build(elemen)
    buffer.seek(0)

    response = HttpResponse(buffer, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="Nilai_{kelas.nama_kelas}.pdf"'
    return response
