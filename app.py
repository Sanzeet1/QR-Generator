from flask import Flask, request, jsonify, send_file, render_template
from flask_cors import CORS
import qrcode
from io import BytesIO
import base64

app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')

def generate_qr_data(qr_type, data):
    """Generate the data string based on QR type"""
    if qr_type == 'url':
        url = data.get('url', '')
        if url and not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        return url
    
    elif qr_type == 'location':
        lat = data.get('latitude', '')
        lon = data.get('longitude', '')
        if lat and lon:
            return f"geo:{lat},{lon}"
        return ''
    
    elif qr_type == 'product':
        product_code = data.get('code', '')
        return product_code
    
    elif qr_type == 'vcard':
        name = data.get('name', '')
        phone = data.get('phone', '')
        email = data.get('email', '')
        organization = data.get('organization', '')
        address = data.get('address', '')
        website = data.get('website', '')
        
        vcard = f"""BEGIN:VCARD
VERSION:3.0
FN:{name}
TEL:{phone}
EMAIL:{email}
ORG:{organization}
ADR:{address}
URL:{website}
END:VCARD"""
        return vcard
    
    elif qr_type == 'text':
        return data.get('text', '')
    
    return ''

def create_qr_image(data, fill_color='#000000', back_color='#ffffff', box_size=10):
    """Create QR code image"""
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=box_size,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color=fill_color, back_color=back_color)
    return img

@app.route('/api/generate', methods=['POST'])
def generate_qr():
    """Generate QR code endpoint"""
    try:
        data = request.get_json()
        
        qr_type = data.get('type', 'text')
        qr_data = data.get('data', {})
        options = data.get('options', {})
        
        fill_color = options.get('fillColor', '#000000')
        back_color = options.get('backColor', '#ffffff')
        box_size = options.get('boxSize', 10)
        
        # Generate QR data string
        qr_data_string = generate_qr_data(qr_type, qr_data)
        
        if not qr_data_string:
            return jsonify({'success': False, 'error': 'No data provided'}), 400
        
        # Create QR image
        img = create_qr_image(qr_data_string, fill_color, back_color, box_size)
        
        # Convert to base64
        buffer = BytesIO()
        img.save(buffer, format='PNG')
        img_str = base64.b64encode(buffer.getvalue()).decode()
        
        return jsonify({
            'success': True,
            'qr_image': f'data:image/png;base64,{img_str}',
            'type': qr_type
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/download/png', methods=['POST'])
def download_png():
    """Download QR as PNG"""
    try:
        data = request.get_json()
        
        qr_type = data.get('type', 'text')
        qr_data = data.get('data', {})
        options = data.get('options', {})
        
        fill_color = options.get('fillColor', '#000000')
        back_color = options.get('backColor', '#ffffff')
        box_size = options.get('boxSize', 10)
        
        qr_data_string = generate_qr_data(qr_type, qr_data)
        img = create_qr_image(qr_data_string, fill_color, back_color, box_size)
        
        buffer = BytesIO()
        img.save(buffer, format='PNG')
        buffer.seek(0)
        
        return send_file(
            buffer,
            mimetype='image/png',
            as_attachment=True,
            download_name=f'qrcode-{qr_type}.png'
        )
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/download/svg', methods=['POST'])
def download_svg():
    """Download QR as SVG"""
    try:
        data = request.get_json()
        
        qr_type = data.get('type', 'text')
        qr_data = data.get('data', {})
        
        qr_data_string = generate_qr_data(qr_type, qr_data)
        
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=4,
        )
        qr.add_data(qr_data_string)
        qr.make(fit=True)
        
        svg_string = qr.to_string()
        
        # Simple SVG generation
        module_count = qr.modules_count
        box_size = 10
        border = 4
        
        svg_header = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {(module_count + 2*border) * box_size} {(module_count + 2*border) * box_size}">
<rect width="100%" height="100%" fill="white"/>
'''
        
        svg_content = svg_header
        for row in range(module_count):
            for col in range(module_count):
                if qr.modules[row, col]:
                    x = (col + border) * box_size
                    y = (row + border) * box_size
                    svg_content += f'<rect x="{x}" y="{y}" width="{box_size}" height="{box_size}" fill="black"/>\n'
        
        svg_content += '</svg>'
        
        buffer = BytesIO()
        buffer.write(svg_content.encode())
        buffer.seek(0)
        
        return send_file(
            buffer,
            mimetype='image/svg+xml',
            as_attachment=True,
            download_name=f'qrcode-{qr_type}.svg'
        )
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    import os
    debug_mode = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(debug=debug_mode, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
