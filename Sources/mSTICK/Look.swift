import AppKit
import CoreText
import SwiftUI

/// Réglages de lecture de Socle : « Police très lisible » (Atkinson Hyperlegible Next, licence OFL), « Taille du texte »
/// (textes seuls) et taille de toute l'interface.
enum Look {
    static let family = "Atkinson Hyperlegible Next"
    static let textSizes: [Double] = [1, 1.15, 1.3, 1.5]
    nonisolated(unsafe) static var legible = false
    nonisolated(unsafe) static var textScale: CGFloat = 1
    nonisolated(unsafe) static var zoom: CGFloat = 1

    private static let registered: Bool = {
        guard let url = Bundle.main.url(forResource: "AtkinsonHyperlegibleNext", withExtension: "ttf", subdirectory: "fonts") else { return false }
        CTFontManagerRegisterFontsForURL(url as CFURL, .process, nil)
        return NSFontManager.shared.availableMembers(ofFontFamily: family)?.isEmpty == false
    }()

    /// La police du système reste en place si l'autre ne peut pas être chargée.
    static func apply(legible on: Bool, textScale scale: Double, zoom level: Double) {
        legible = on && registered
        textScale = CGFloat(scale)
        zoom = CGFloat(level)
    }

    static func ns(_ size: CGFloat, bold: Bool = false) -> NSFont {
        let s = size * textScale
        let system = bold ? NSFont.boldSystemFont(ofSize: s) : NSFont.systemFont(ofSize: s)
        guard legible, let f = NSFontManager.shared.font(withFamily: family, traits: bold ? .boldFontMask : [], weight: bold ? 9 : 5, size: s) else { return system }
        return f
    }
}

extension Font {
    /// Police d'un texte de l'interface : taille du texte choisie, police très lisible si cochée (la chasse fixe le reste).
    static func ui(size: CGFloat, weight: Font.Weight = .regular, design: Font.Design = .default) -> Font {
        let s = size * Look.textScale
        guard Look.legible, design == .default else { return .system(size: s, weight: weight, design: design) }
        return .custom(Look.family, fixedSize: s).weight(weight)
    }
}

extension View {
    /// Style typographique Socle, avec la police et la taille du texte choisies.
    func txt(_ style: Socle.TextStyle) -> some View {
        font(.ui(size: style.pointSize, weight: style.weight, design: style.mono ? .monospaced : .default))
            .tracking(style.tracking * style.pointSize * Look.textScale)
    }
}

extension Button where Label == AnyView {
    /// Bouton dont le libellé suit la police et la taille du texte.
    init(txt title: String, action: @escaping () -> Void) {
        self.init(action: action) { AnyView(Text(title).txt(Socle.T.button)) }
    }
}

/// Reconstruit le contenu quand la police ou les tailles changent.
struct LookRoot<Content: View>: View {
    @ObservedObject var prefs = Prefs.shared
    @ViewBuilder let content: () -> Content
    var body: some View { content().id("\(prefs.legibleFont)-\(prefs.textSize)-\(prefs.zoom)") }
}

/// Fenêtre ou panneau entièrement à la taille de l'interface.
struct ZoomRoot<Content: View>: View {
    @ObservedObject var prefs = Prefs.shared
    @ViewBuilder let content: () -> Content
    var body: some View {
        ZoomedContent(zoom: CGFloat(prefs.zoom)) { content().id("\(prefs.legibleFont)-\(prefs.textSize)") }
    }
}

/// Choix segmenté dont les libellés grandissent avec le texte (le sélecteur de macOS ne le fait pas).
struct Segments: View {
    let values: [Double]
    let current: Double
    let pick: (Double) -> Void
    var body: some View {
        HStack(spacing: 4) {
            ForEach(values, id: \.self) { v in
                let on = abs(v - current) < 0.001
                Button { pick(v) } label: {
                    Text("\(Int((v * 100).rounded())) %").txt(Socle.T.body).fixedSize()
                        .padding(.horizontal, 8).frame(minHeight: Socle.M.sizeControl)
                        .foregroundStyle(Socle.C.textStrong)
                        .background(on ? Socle.C.accent.opacity(0.22) : Socle.C.surfaceRaised)
                        .overlay(Rectangle().stroke(on ? Socle.C.accent : Socle.C.border))
                        .contentShape(Rectangle())
                }.buttonStyle(.plain)
            }
        }
    }
}
